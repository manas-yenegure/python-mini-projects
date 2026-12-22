# Amazon Price Tracker

A Python script that checks a product's price and emails me when it drops below my target.

## Project structure

```
amazon-price-tracker/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/manas-yenegure/python-mini-projects.git
   cd python-mini-projects
   cd "Amazon Price Tracker"
   ```
2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Create your `.env`
   ```bash
   cp .env.example .env
   ```
   Fill in:
   ```
   SMTP_ADDRESS=smtp.gmail.com
   EMAIL_ADDRESS=your_email@example.com
   EMAIL_PASSWORD=your_app_password
   ```
   For Gmail, use an [app password](https://support.google.com/accounts/answer/185833), not your normal password.

   Optional settings:
   ```
   PRODUCT_URL=<link to the product page>
   BUY_PRICE=100
   ```

## Usage

```bash
python main.py
```

It prints the product title and current price. If the price is under `BUY_PRICE`, you get an email with the link.

The script defaults to the practice page from the course. Point `PRODUCT_URL` at an Amazon product to track a real one.

## Notes

- Amazon blocks scrapers often, so the live site may return a captcha page. The script sends browser-like headers, but it isn't guaranteed to work.
- Run it daily with cron (Linux/Mac) or Task Scheduler (Windows).
- Never commit your `.env`. It's already in `.gitignore`.
