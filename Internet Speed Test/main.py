import os
import sys
import time

from dotenv import load_dotenv
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

load_dotenv()

PROMISED_DOWN = float(os.getenv("PROMISED_DOWN", 150))
PROMISED_UP = float(os.getenv("PROMISED_UP", 10))
SPEEDTEST_WAIT = int(os.getenv("SPEEDTEST_WAIT", 60))
DRY_RUN = os.getenv("DRY_RUN", "false").lower() == "true"

TWITTER_EMAIL = os.getenv("TWITTER_EMAIL")
TWITTER_PASSWORD = os.getenv("TWITTER_PASSWORD")
TWITTER_USERNAME = os.getenv("TWITTER_USERNAME")

if not TWITTER_EMAIL or not TWITTER_PASSWORD:
    sys.exit("Missing TWITTER_EMAIL or TWITTER_PASSWORD. Copy .env.example to .env and fill it in.")


class InternetSpeedTwitterBot:
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 15)
        self.down = 0.0
        self.up = 0.0

    def accept_cookies(self):
        try:
            banner = WebDriverWait(self.driver, 3).until(
                ec.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))
            )
            banner.click()
        except TimeoutException:
            pass

    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/")
        self.accept_cookies()

        self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, ".start-button a"))).click()

        # the page gives no clear "finished" signal, so I just wait out the test
        time.sleep(SPEEDTEST_WAIT)

        try:
            self.down = float(self.driver.find_element(By.CSS_SELECTOR, ".download-speed").text)
            self.up = float(self.driver.find_element(By.CSS_SELECTOR, ".upload-speed").text)
        except ValueError:
            raise RuntimeError("Speed test didn't finish in time. Try a bigger SPEEDTEST_WAIT.")

    def login_to_twitter(self):
        self.driver.get("https://x.com/i/flow/login")

        email_input = self.wait.until(
            ec.presence_of_element_located((By.CSS_SELECTOR, "input[autocomplete='username']"))
        )
        email_input.send_keys(TWITTER_EMAIL, Keys.ENTER)

        self.confirm_username_if_asked()

        password_input = self.wait.until(
            ec.presence_of_element_located((By.CSS_SELECTOR, "input[name='password']"))
        )
        password_input.send_keys(TWITTER_PASSWORD, Keys.ENTER)

    def confirm_username_if_asked(self):
        # X sometimes adds an extra "confirm your username" step after the email
        try:
            username_input = WebDriverWait(self.driver, 3).until(
                ec.presence_of_element_located((By.CSS_SELECTOR, "input[data-testid='ocfEnterTextTextInput']"))
            )
        except TimeoutException:
            return

        if not TWITTER_USERNAME:
            raise RuntimeError("X asked for your username. Set TWITTER_USERNAME in .env.")
        username_input.send_keys(TWITTER_USERNAME, Keys.ENTER)

    def tweet_at_provider(self):
        message = (
            f"Hey Internet Provider, why is my internet speed {self.down:g}down/{self.up:g}up "
            f"when I pay for {PROMISED_DOWN:g}down/{PROMISED_UP:g}up?"
        )

        self.login_to_twitter()
        compose_box = self.wait.until(
            ec.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='tweetTextarea_0']"))
        )
        compose_box.send_keys(message)

        if DRY_RUN:
            print(f"Dry run, not posting: {message}")
            return

        self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='tweetButtonInline']"))).click()
        time.sleep(3)
        print("Tweet sent.")

    def close(self):
        self.driver.quit()


def main():
    bot = InternetSpeedTwitterBot()

    try:
        bot.get_internet_speed()
        print(f"Download: {bot.down:g} Mbps | Upload: {bot.up:g} Mbps")

        if bot.down < PROMISED_DOWN or bot.up < PROMISED_UP:
            bot.tweet_at_provider()
        else:
            print("Speeds look fine, no tweet needed.")
    except RuntimeError as error:
        sys.exit(str(error))
    except WebDriverException as error:
        sys.exit(f"Browser error: {error.msg}")
    finally:
        bot.close()


if __name__ == "__main__":
    main()
