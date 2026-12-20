# Instagram Follower Bot

A Selenium script that logs into Instagram, opens the followers list of a target account, scrolls through it, and prints the profile links it finds.

Built as part of the 100 Days of Code Python course (Day 52).

> **Note:** Automating Instagram may go against its Terms of Use, and repeated logins can trigger security checks or restrictions. Use a throwaway account and keep it to learning purposes.

## Project structure

```
instagram-follower-bot/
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
   cd "Instagram Bot"
   python main.py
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

4. Create your `.env` file from the template and fill in your details:
   ```bash
   cp .env.example .env          # Windows: copy .env.example .env
   ```

   | Variable | Description |
   | --- | --- |
   | `INSTA_USERNAME` | Your Instagram username |
   | `INSTA_PASSWORD` | Your Instagram password |
   | `TARGET_ACCOUNT` | Account whose followers to list (defaults to `buzzfeedtasty`) |

5. Make sure Google Chrome is installed. Selenium 4.6+ downloads a matching driver automatically.

## Usage

```bash
python main.py
```

Chrome opens and logs in. If Instagram asks for a verification step, complete it in the browser and press Enter in the terminal. The script then scrolls the followers list and prints the profile URLs.

You can change `SCROLL_COUNT` at the top of `main.py` to load more or fewer followers.

## Troubleshooting

- **Followers list not found:** Instagram changes its markup often. Update the selectors in `open_followers()`.
- **Login keeps failing:** Log in manually once in a normal browser to clear any security prompts.

## Never commit your `.env`

It's listed in `.gitignore`. Double-check with `git status` before your first push.
