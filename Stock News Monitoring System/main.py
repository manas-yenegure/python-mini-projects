import os
import sys

import requests
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

# Stock and company to monitor
STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

# Load credentials from the local .env file
STOCK_API_KEY = os.getenv("STOCK_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
VIRTUAL_TWILIO_NUMBER = os.getenv("VIRTUAL_TWILIO_NUMBER")
VERIFIED_NUMBER = os.getenv("VERIFIED_NUMBER")

STOCK_CHANGE_THRESHOLD = 5  # Send news when the absolute change is 5% or more.


def get_required_environment_variables():
    """Stop early if any required environment variable is missing."""
    required = {
        "STOCK_API_KEY": STOCK_API_KEY,
        "NEWS_API_KEY": NEWS_API_KEY,
        "TWILIO_SID": TWILIO_SID,
        "TWILIO_AUTH_TOKEN": TWILIO_AUTH_TOKEN,
        "VIRTUAL_TWILIO_NUMBER": VIRTUAL_TWILIO_NUMBER,
        "VERIFIED_NUMBER": VERIFIED_NUMBER,
    }

    missing = [name for name, value in required.items() if not value]
    if missing:
        raise RuntimeError(
            "Missing environment variables: "
            + ", ".join(missing)
            + ". Copy .env.example to .env and add your credentials."
        )


def get_stock_change():
    """Return the latest two daily closing prices and their percentage change."""
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": STOCK_NAME,
        "apikey": STOCK_API_KEY,
    }

    response = requests.get(STOCK_ENDPOINT, params=params, timeout=20)
    response.raise_for_status()
    payload = response.json()

    time_series = payload.get("Time Series (Daily)")
    if not time_series:
        detail = payload.get("Note") or payload.get("Information") or payload.get("Error Message")
        raise RuntimeError(f"Could not retrieve stock data. API response: {detail or payload}")

    daily_data = list(time_series.values())
    if len(daily_data) < 2:
        raise RuntimeError("Not enough daily stock data was returned.")

    latest_close = float(daily_data[0]["4. close"])
    previous_close = float(daily_data[1]["4. close"])

    if previous_close == 0:
        raise RuntimeError("Previous closing price is zero; cannot calculate percentage change.")

    difference = latest_close - previous_close
    percentage_change = (difference / previous_close) * 100
    direction = "🔺" if difference >= 0 else "🔻"

    return latest_close, previous_close, percentage_change, direction


def get_news_articles():
    """Fetch up to three news articles about the company."""
    params = {
        "apiKey": NEWS_API_KEY,
        "qInTitle": COMPANY_NAME,
        "sortBy": "publishedAt",
        "pageSize": 3,
        "language": "en",
    }

    response = requests.get(NEWS_ENDPOINT, params=params, timeout=20)
    response.raise_for_status()
    payload = response.json()

    if payload.get("status") != "ok":
        raise RuntimeError(f"NewsAPI error: {payload.get('message', payload)}")

    return payload.get("articles", [])[:3]


def send_news_alerts(articles, percentage_change, direction):
    """Send each news article as a separate SMS using Twilio."""
    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

    if not articles:
        print("No matching news articles were found.")
        return

    for article in articles:
        title = article.get("title") or "No title available"
        description = article.get("description") or "No description available"

        message_body = (
            f"{STOCK_NAME}: {direction}{percentage_change:+.2f}%\n"
            f"Headline: {title}\n"
            f"Brief: {description}"
        )

        message = client.messages.create(
            body=message_body,
            from_=VIRTUAL_TWILIO_NUMBER,
            to=VERIFIED_NUMBER,
        )
        print(f"SMS sent. Twilio message SID: {message.sid}")


def main():
    try:
        get_required_environment_variables()

        latest, previous, percentage_change, direction = get_stock_change()
        print(f"{STOCK_NAME} latest close: {latest:.2f}")
        print(f"Previous close: {previous:.2f}")
        print(f"Change: {percentage_change:+.2f}%")

        if abs(percentage_change) >= STOCK_CHANGE_THRESHOLD:
            print("Significant stock movement detected. Fetching news...")
            articles = get_news_articles()
            send_news_alerts(articles, percentage_change, direction)
        else:
            print(
                f"Stock movement is below the {STOCK_CHANGE_THRESHOLD}% "
                "threshold. No news alert will be sent."
            )

    except (requests.RequestException, RuntimeError, KeyError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
