import os
import smtplib

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

SMTP_ADDRESS = os.environ["SMTP_ADDRESS"]
EMAIL_ADDRESS = os.environ["EMAIL_ADDRESS"]
EMAIL_PASSWORD = os.environ["EMAIL_PASSWORD"]

PRODUCT_URL = os.getenv("PRODUCT_URL", "https://appbrewery.github.io/instant_pot/")
BUY_PRICE = float(os.getenv("BUY_PRICE", 100))

# Amazon turns away requests that don't look like a browser
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}


def get_product():
    response = requests.get(PRODUCT_URL, headers=HEADERS, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.content, "html.parser")

    price_text = soup.find(class_="a-offscreen").get_text()
    price = float(price_text.split("$")[1].replace(",", ""))
    title = soup.find(id="productTitle").get_text().strip()

    return title, price


def send_alert(title, price):
    message = f"{title} is on sale for ${price}!\n{PRODUCT_URL}"

    with smtplib.SMTP(SMTP_ADDRESS, port=587) as connection:
        connection.starttls()
        connection.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        connection.sendmail(
            from_addr=EMAIL_ADDRESS,
            to_addrs=EMAIL_ADDRESS,
            msg=f"Subject:Amazon Price Alert!\n\n{message}".encode("utf-8"),
        )


if __name__ == "__main__":
    title, price = get_product()
    print(f"{title}: ${price}")

    if price < BUY_PRICE:
        send_alert(title, price)
        print("Price is below your target, email sent.")
