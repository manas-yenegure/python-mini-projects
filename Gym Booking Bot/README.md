# Gym Booking Bot

A Selenium script that logs into a gym booking site and books (or waitlists) every class that matches your preferred days and time. By default that's Tuesday and Thursday at 6:00 PM. Afterwards it checks the My Bookings page to confirm everything went through.

## Project structure

```
gym-booking-bot/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9+
- Google Chrome (Selenium 4.6+ downloads the matching driver automatically)

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/manas-yenegure/python-mini-projects.git
   cd python-mini-projects
   cd "Gym Booking Bot"
   ```

2. Create and activate a virtual environment
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Create your `.env`
   ```bash
   cp .env.example .env
   ```
   Then add your login details:
   ```
   GYM_EMAIL=your_email@example.com
   GYM_PASSWORD=your_password
   ```

## Configuration

| Variable | Required | Default | What it does |
|---|---|---|---|
| `GYM_EMAIL` | yes | | Login email |
| `GYM_PASSWORD` | yes | | Login password |
| `GYM_URL` | no | `https://appbrewery.github.io/gym/` | Booking site |
| `BOOKING_DAYS` | no | `Tue,Thu` | Comma-separated day abbreviations |
| `BOOKING_TIME` | no | `6:00 PM` | Class start time to match |

## Usage

```bash
python main.py
```

The script prints each class it books, waitlists, or finds already booked, then a verification summary. It exits with an error code if any booking is missing from My Bookings.

## Notes

- A `chrome_profile/` folder is created on first run so your session persists. It's git-ignored.
- If the site's markup changes, the element IDs in `main.py` may need updating.
- Practice project from the 100 Days of Code course.
