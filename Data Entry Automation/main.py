import os
import sys

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

load_dotenv()

FORM_URL = os.getenv("GOOGLE_FORM_URL")
LISTINGS_URL = os.getenv("LISTINGS_URL", "https://appbrewery.github.io/Zillow-Clone/")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_5) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/84.0.4147.125 Safari/537.36"
    ),
    "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8",
}


def scrape_listings():
    response = requests.get(LISTINGS_URL, headers=HEADERS, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    links = [a["href"] for a in soup.select(".StyledPropertyCardDataWrapper a")]
    addresses = [
        tag.get_text().replace(" | ", " ").strip()
        for tag in soup.select(".StyledPropertyCardDataWrapper address")
    ]
    # Prices come as "$2,895+/mo" or "$3,000/mo", so drop the "+" extras and the suffix
    prices = [
        tag.get_text().replace("/mo", "").split("+")[0]
        for tag in soup.select(".PropertyCardWrapper span")
        if "$" in tag.text
    ]

    if not len(links) == len(addresses) == len(prices):
        print(
            f"Warning: mismatched counts "
            f"({len(addresses)} addresses, {len(prices)} prices, {len(links)} links)"
        )

    return list(zip(addresses, prices, links))


def submit_listing(driver, wait, address, price, link):
    driver.get(FORM_URL)

    # Fields are filled in the order they appear in the form
    fields = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'input[type="text"]'))
    )
    for field, value in zip(fields, (address, price, link)):
        field.send_keys(value)

    driver.find_element(By.XPATH, '//span[text()="Submit"]').click()
    wait.until(EC.url_contains("formResponse"))


def main():
    if not FORM_URL:
        sys.exit("Set GOOGLE_FORM_URL in your .env file.")

    try:
        listings = scrape_listings()
    except requests.RequestException as error:
        sys.exit(f"Could not fetch listings: {error}")

    if not listings:
        sys.exit("No listings found. The page structure may have changed.")

    print(f"Scraped {len(listings)} listings")

    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)
    submitted = 0

    try:
        for address, price, link in listings:
            try:
                submit_listing(driver, wait, address, price, link)
                submitted += 1
            except (TimeoutException, WebDriverException) as error:
                print(f"Failed to submit {address}: {error.__class__.__name__}")
    finally:
        driver.quit()

    print(f"Submitted {submitted} of {len(listings)} listings")


if __name__ == "__main__":
    main()
