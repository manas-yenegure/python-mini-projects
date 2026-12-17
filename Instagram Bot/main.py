import os
import time

from dotenv import load_dotenv  
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

load_dotenv()

USERNAME = os.getenv("INSTA_USERNAME")
PASSWORD = os.getenv("INSTA_PASSWORD")
TARGET_ACCOUNT = os.getenv("TARGET_ACCOUNT", "buzzfeedtasty")
SCROLL_COUNT = 10
SCROLL_PAUSE = 2

FIND_SCROLLABLE_JS = """
const dialog = arguments[0];
const scrollable = [...dialog.querySelectorAll('div')].find(
    el => el.scrollHeight > el.clientHeight && getComputedStyle(el).overflowY !== 'visible'
);
return scrollable || dialog;
"""


class InstaFollower:
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 15)

    def login(self):
        self.driver.get("https://www.instagram.com/accounts/login/")
        try:
            username_field = self.wait.until(
                EC.presence_of_element_located((By.NAME, "username"))
            )
        except TimeoutException:
            raise RuntimeError("Login page did not load.")

        password_field = self.driver.find_element(By.NAME, "password")
        username_field.send_keys(USERNAME)
        password_field.send_keys(PASSWORD)
        password_field.send_keys(Keys.ENTER)

    def open_followers(self):
        self.driver.get(f"https://www.instagram.com/{TARGET_ACCOUNT}/")
        try:
            followers_link = self.wait.until(
                EC.element_to_be_clickable(
                    (By.CSS_SELECTOR, f'a[href="/{TARGET_ACCOUNT}/followers/"]')
                )
            )
            followers_link.click()
            return self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '[role="dialog"]'))
            )
        except TimeoutException:
            raise RuntimeError(f"Could not open the followers list for {TARGET_ACCOUNT}.")

    def scroll_followers(self, dialog):
        # The dialog itself often doesn't scroll, an inner div does
        scroll_box = self.driver.execute_script(FIND_SCROLLABLE_JS, dialog)

        for _ in range(SCROLL_COUNT):
            self.driver.execute_script(
                "arguments[0].scrollTop = arguments[0].scrollHeight", scroll_box
            )
            time.sleep(SCROLL_PAUSE)

    def get_follower_links(self):
        links = self.driver.find_elements(By.CSS_SELECTOR, '[role="dialog"] a[href]')
        profiles = {link.get_attribute("href") for link in links}
        return sorted(url for url in profiles if url and "instagram.com/" in url)

    def close(self):
        self.driver.quit()


def main():
    if not USERNAME or not PASSWORD:
        raise SystemExit("Set INSTA_USERNAME and INSTA_PASSWORD in your .env file.")

    bot = InstaFollower()
    try:
        bot.login()
        input("Finish any security checks in the browser, then press Enter...")

        dialog = bot.open_followers()
        bot.scroll_followers(dialog)

        profiles = bot.get_follower_links()
        print(f"Found {len(profiles)} profiles")
        for url in profiles:
            print(url)
    except (RuntimeError, WebDriverException) as error:
        print(f"Error: {error}")
    finally:
        bot.close()


if __name__ == "__main__":
    main()
