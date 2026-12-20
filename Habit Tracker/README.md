# Habit Tracker

A small Python script that logs my daily cycling distance to a [Pixela](https://pixe.la) graph, so I can see my consistency as a contribution-style heatmap.

## Features

- Log today's distance in km
- Update or delete today's entry
- One-time helpers to create your Pixela user and graph

## Project structure

```
pixela-cycling-tracker/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

1. Clone the repo and move into it
   ```bash
   git clone https://github.com/manas-yenegure/python-mini-projects.git
   cd python-mini-projects
   cd "Habit Tracker"
   python main.py
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Create your `.env` file
   ```bash
   cp .env.example .env
   ```
   Then fill in:
   ```
   PIXELA_USERNAME=your_username
   PIXELA_TOKEN=your_self_generated_token
   PIXELA_GRAPH_ID=your_graph_id
   ```
   The token is something you make up yourself (8 to 128 characters). Pixela stores it when you create the user.

## Usage

```bash
python main.py
```

First run only: pick option 4 (create user), then option 5 (create graph). After that, option 1 is all you need each day.

Your graph lives at `https://pixe.la/v1/users/<username>/graphs/<graph_id>.html`.

## Notes

- Never commit your `.env`. It's already in `.gitignore`.
- Built while following the 100 Days of Code Pixela project, then tidied up for GitHub.
