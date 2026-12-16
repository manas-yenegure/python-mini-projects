import os
from time import time

from dotenv import load_dotenv
from selenium import webdriver
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    TimeoutException,
    WebDriverException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

load_dotenv()

GAME_URL = os.getenv("GAME_URL", "https://ozh.github.io/cookieclicker/")
RUN_MINUTES = float(os.getenv("RUN_MINUTES", 5))
BUY_INTERVAL = int(os.getenv("BUY_INTERVAL", 5))


def start_game(driver):
    driver.get(GAME_URL)
    wait = WebDriverWait(driver, 15)

    try:
        wait.until(EC.element_to_be_clickable((By.ID, "langSelect-EN"))).click()
    except TimeoutException:
        print("No language prompt, moving on")

    return wait.until(EC.element_to_be_clickable((By.ID, "bigCookie")))


def buy_best_upgrade(driver):
    # affordable products show up with the "enabled" class, and the priciest is last
    affordable = driver.find_elements(By.CSS_SELECTOR, "div.product.unlocked.enabled")
    if not affordable:
        return

    best = affordable[-1]
    try:
        name = best.get_attribute("id")
        best.click()
        print(f"Bought {name}")
    except StaleElementReferenceException:
        # the store re-renders after every purchase, so just try again next round
        pass


def get_cookie_count(driver):
    try:
        return driver.find_element(By.ID, "cookies").text.splitlines()[0]
    except NoSuchElementException:
        return "unknown"


def main():
    driver = webdriver.Chrome()

    try:
        cookie = start_game(driver)
        end_time = time() + RUN_MINUTES * 60
        next_buy = time() + BUY_INTERVAL

        while time() < end_time:
            cookie.click()

            if time() >= next_buy:
                buy_best_upgrade(driver)
                next_buy = time() + BUY_INTERVAL

        print(f"Final result: {get_cookie_count(driver)}")
    except WebDriverException as error:
        print(f"Browser error: {error.msg}")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
