# Stock News Monitoring System

A Python project that monitors the daily closing price of a selected stock. When the percentage change reaches the configured threshold, it retrieves recent company news and sends each article as an SMS using Twilio.

## Features

- Retrieves daily stock prices from Alpha Vantage.
- Calculates the percentage change between the latest two available closing prices.
- Checks for related company news through NewsAPI when the movement reaches the configured threshold.
- Sends up to three news alerts through Twilio SMS.
- Loads API keys and phone numbers from environment variables instead of storing credentials in the source code.

## Requirements

- Python 3.9 or later
- An Alpha Vantage API key
- A NewsAPI API key
- A Twilio account and valid sender/recipient numbers

## Setup

1. Clone this repository or download the project.
2. Open a terminal in the project directory.
3. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create your local environment file by copying `.env.example` to `.env`:

   Windows PowerShell:

   ```powershell
   Copy-Item .env.example .env
   ```

   macOS/Linux:

   ```bash
   cp .env.example .env
   ```

6. Open `.env` and enter your own API keys, Twilio credentials, and phone numbers. Never commit `.env` to GitHub.

## Run

```bash
python main.py
```

## Configuration

Edit `STOCK_NAME`, `COMPANY_NAME`, and `STOCK_CHANGE_THRESHOLD` near the top of `main.py` to monitor a different stock/company or change the alert threshold.

## Notes

- The program uses the two most recent daily records returned by Alpha Vantage; these may not represent consecutive calendar days because markets close on weekends and holidays.
- API providers may impose rate limits or return informational messages when limits are reached.
- Twilio may require a verified recipient number or an appropriately configured account. SMS charges and account restrictions may apply.
- Keep all credentials private. If a key or token has ever been committed or shared, revoke/rotate it before using the project again.
