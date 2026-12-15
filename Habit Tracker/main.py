import os
import sys
from datetime import datetime

import requests
from dotenv import load_dotenv

load_dotenv()

USERNAME = os.getenv("PIXELA_USERNAME")
TOKEN = os.getenv("PIXELA_TOKEN")
GRAPH_ID = os.getenv("PIXELA_GRAPH_ID")

if not all([USERNAME, TOKEN, GRAPH_ID]):
    sys.exit("Missing keys. Copy .env.example to .env and fill it in first.")

BASE_URL = "https://pixe.la/v1/users"
GRAPH_URL = f"{BASE_URL}/{USERNAME}/graphs"
HEADERS = {"X-USER-TOKEN": TOKEN}


def show(response):
    print(response.status_code, response.text)


def create_user():
    params = {
        "token": TOKEN,
        "username": USERNAME,
        "agreeTermsOfService": "yes",
        "notMinor": "yes",
    }
    show(requests.post(BASE_URL, json=params, timeout=10))


def create_graph():
    config = {
        "id": GRAPH_ID,
        "name": "Cycling Graph",
        "unit": "Km",
        "type": "float",
        "color": "ajisai",
    }
    show(requests.post(GRAPH_URL, json=config, headers=HEADERS, timeout=10))


def pixel_url(date):
    return f"{GRAPH_URL}/{GRAPH_ID}/{date}"


def add_pixel():
    today = datetime.now().strftime("%Y%m%d")
    km = input("How many kilometers did you cycle today? ")
    data = {"date": today, "quantity": km}
    show(requests.post(f"{GRAPH_URL}/{GRAPH_ID}", json=data, headers=HEADERS, timeout=10))


def update_pixel():
    today = datetime.now().strftime("%Y%m%d")
    km = input("New distance for today (km): ")
    show(requests.put(pixel_url(today), json={"quantity": km}, headers=HEADERS, timeout=10))


def delete_pixel():
    today = datetime.now().strftime("%Y%m%d")
    show(requests.delete(pixel_url(today), headers=HEADERS, timeout=10))


ACTIONS = {
    "1": ("Log today's ride", add_pixel),
    "2": ("Update today's ride", update_pixel),
    "3": ("Delete today's ride", delete_pixel),
    "4": ("Create user (first time only)", create_user),
    "5": ("Create graph (first time only)", create_graph),
}


def main():
    for key, (label, _) in ACTIONS.items():
        print(f"{key}. {label}")

    choice = input("Pick one: ").strip()
    if choice not in ACTIONS:
        sys.exit("Not a valid option.")

    ACTIONS[choice][1]()


if __name__ == "__main__":
    main()
