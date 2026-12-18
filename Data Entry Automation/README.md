# Data Entry Automation

Scrapes rental listings (address, price and link) with BeautifulSoup, then uses Selenium to submit each one into a Google Form, which feeds a Google Sheet.

Built as part of the 100 Days of Code Python course (Day 53). It uses the course's Zillow clone site instead of the real Zillow.

## Project structure

```
rental-form-automation/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

1. Clone the repo and enter the folder:
   ```bash
   git clone https://github.com/manas-yenegure/python-mini-projects.git
   cd python-mini-projects
   cd "Data Entry Automation"
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create your Google Form with three **short answer** questions, in this order:
   1. Address
   2. Price
   3. Link

   Then copy the form's public link (the `viewform` URL).

5. Create your `.env` file from the template:
   ```bash
   cp .env.example .env          # Windows: copy .env.example .env
   ```

   | Variable | Description |
   | --- | --- |
   | `GOOGLE_FORM_URL` | Link to your Google Form |
   | `LISTINGS_URL` | Page to scrape (defaults to the Zillow clone) |

6. Make sure Google Chrome is installed. Selenium 4.6+ downloads a matching driver automatically.

## Usage

```bash
python main.py
```

The script scrapes the listings, opens Chrome, and submits one form entry per listing. A summary prints at the end. To see the results, open the form's **Responses** tab and link it to a Google Sheet.

## Troubleshooting

- **Nothing scraped:** the CSS selectors in `scrape_listings()` may not match the page. Inspect the page and update them.
- **Submissions fail:** the form must have exactly three short answer fields in the order above, and the submit button must read "Submit".
- **Form language:** if your Google account shows forms in another language, change the `//span[text()="Submit"]` locator in `submit_listing()`.

## Never commit your `.env`

It's listed in `.gitignore`. Check `git status` before your first push.
