# Internet Speed Twitter Bot

A Selenium bot that runs a speed test on [Speedtest.net](https://www.speedtest.net/) and, if your connection is slower than what you pay for, tweets at your internet provider about it.

## Project structure

```
internet-speed-twitter-bot/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

- Python 3.9+
- Google Chrome (Selenium 4.6+ downloads the matching driver automatically)
- An X (Twitter) account

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/manas-yenegure/python-mini-projects.git
   cd python-mini-projects
   cd "Internet Speed Test"
   python main.py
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
   Add your login and the speeds you're paying for:
   ```
   TWITTER_EMAIL=your_email@example.com
   TWITTER_PASSWORD=your_password
   PROMISED_DOWN=150
   PROMISED_UP=10
   ```

## Configuration

| Variable | Required | Default | What it does |
|---|---|---|---|
| `TWITTER_EMAIL` | yes | | X login email |
| `TWITTER_PASSWORD` | yes | | X password |
| `TWITTER_USERNAME` | no | | Your handle, for when X asks you to confirm it |
| `PROMISED_DOWN` | no | `150` | Download speed you pay for (Mbps) |
| `PROMISED_UP` | no | `10` | Upload speed you pay for (Mbps) |
| `SPEEDTEST_WAIT` | no | `60` | Seconds to wait for the speed test |
| `DRY_RUN` | no | `false` | `true` types the tweet but doesn't post it |

## Usage

Try it with `DRY_RUN=true` first, then switch it off.

```bash
python main.py
```

The bot prints your speeds and only tweets if download or upload is below the promised speed.

## Notes

- X changes its pages often and can block automated logins with captchas or extra verification. If login fails, the selectors in `main.py` may need updating.
- Automating X may go against its terms of service. Use a throwaway account, or switch to the official API for anything serious.
- Practice project from the 100 Days of Code course.
