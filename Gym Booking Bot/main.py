import os
import sys
import time

from dotenv import load_dotenv
from selenium import webdriver
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    WebDriverException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

load_dotenv()

EMAIL = os.getenv("GYM_EMAIL")
PASSWORD = os.getenv("GYM_PASSWORD")
URL = os.getenv("GYM_URL", "https://appbrewery.github.io/gym/")
BOOKING_DAYS = [day.strip() for day in os.getenv("BOOKING_DAYS", "Tue,Thu").split(",")]
BOOKING_TIME = os.getenv("BOOKING_TIME", "6:00 PM")

if not EMAIL or not PASSWORD:
    sys.exit("Missing GYM_EMAIL or GYM_PASSWORD. Copy .env.example to .env and fill it in.")


def retry(func, retries=7):
    # the site is slow to respond sometimes, so timeouts get a few more shots
    for attempt in range(retries):
        try:
            return func()
        except TimeoutException:
            if attempt == retries - 1:
                raise
            time.sleep(1)


def is_target_class(day_text, time_text):
    return any(day in day_text for day in BOOKING_DAYS) and BOOKING_TIME in time_text


def create_driver():
    options = webdriver.ChromeOptions()
    # keeps the login and bookings between runs
    options.add_argument(f"--user-data-dir={os.path.join(os.getcwd(), 'chrome_profile')}")
    return webdriver.Chrome(options=options)


def login(driver, wait):
    wait.until(ec.element_to_be_clickable((By.ID, "login-button"))).click()

    email_input = wait.until(ec.presence_of_element_located((By.ID, "email-input")))
    email_input.clear()
    email_input.send_keys(EMAIL)

    password_input = driver.find_element(By.ID, "password-input")
    password_input.clear()
    password_input.send_keys(PASSWORD)

    driver.find_element(By.ID, "submit-button").click()
    wait.until(ec.presence_of_element_located((By.ID, "schedule-page")))


def click_and_confirm(button, expected_text, wait):
    button.click()
    wait.until(lambda _: button.text == expected_text)


def book_classes(driver, wait):
    counts = {"booked": 0, "waitlisted": 0, "already": 0}

    for card in driver.find_elements(By.CSS_SELECTOR, "div[id^='class-card-']"):
        day = card.find_element(By.XPATH, "./ancestor::div[contains(@id, 'day-group-')]")
        day_title = day.find_element(By.TAG_NAME, "h2").text
        time_text = card.find_element(By.CSS_SELECTOR, "p[id^='class-time-']").text

        if not is_target_class(day_title, time_text):
            continue

        name = card.find_element(By.CSS_SELECTOR, "h3[id^='class-name-']").text
        button = card.find_element(By.CSS_SELECTOR, "button[id^='book-button-']")
        label = f"{name} on {day_title}"
        status = button.text

        if status in ("Booked", "Waitlisted"):
            print(f"✓ Already {status.lower()}: {label}")
            counts["already"] += 1
        elif status == "Book Class":
            retry(lambda: click_and_confirm(button, "Booked", wait))
            print(f"✓ Booked: {label}")
            counts["booked"] += 1
        elif status == "Join Waitlist":
            retry(lambda: click_and_confirm(button, "Waitlisted", wait))
            print(f"✓ Joined waitlist: {label}")
            counts["waitlisted"] += 1

    return counts


def get_my_bookings(driver, wait):
    wait.until(ec.element_to_be_clickable((By.ID, "my-bookings-link"))).click()
    wait.until(ec.presence_of_element_located((By.ID, "my-bookings-page")))

    cards = driver.find_elements(By.CSS_SELECTOR, "div[id*='card-']")
    if not cards:
        raise TimeoutException("No booking cards found")
    return cards


def count_verified_bookings(driver, wait):
    verified = 0

    for card in retry(lambda: get_my_bookings(driver, wait)):
        try:
            when = card.find_element(By.XPATH, ".//p[strong[text()='When:']]").text
        except NoSuchElementException:
            continue

        if is_target_class(when, when):
            print(f"  ✓ Verified: {card.find_element(By.TAG_NAME, 'h3').text}")
            verified += 1

    return verified


def main():
    driver = create_driver()
    wait = WebDriverWait(driver, 2)

    try:
        driver.get(URL)
        retry(lambda: login(driver, wait))

        counts = book_classes(driver, wait)
        total = sum(counts.values())
        print(f"\nTotal {'/'.join(BOOKING_DAYS)} {BOOKING_TIME} classes: {total}")

        verified = count_verified_bookings(driver, wait)
        print(f"\nExpected: {total} | Found: {verified}")

        if total == verified:
            print("✅ All bookings verified!")
        else:
            print(f"❌ Missing {total - verified}")
            sys.exit(1)
    except (TimeoutException, WebDriverException) as error:
        sys.exit(f"Something went wrong: {error.msg}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
