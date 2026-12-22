# Blog Website using Flask

A Python mini project: a multi-page blog built with **Flask**, **Jinja** templates and the Start Bootstrap **Clean Blog** theme. Posts are loaded from a JSON API.

## Features

- Home page listing all blog posts
- A separate page for each post (`/post/<id>`)
- About and Contact pages
- Shared header and footer using Jinja `include`
- Responsive layout with a navigation bar that reappears when you scroll up

## Tech Stack

| Area | Technology |
|---|---|
| Language | Python 3 |
| Backend | Flask, Requests |
| Templates | Jinja2 |
| Frontend | HTML, CSS (Bootstrap 5), JavaScript |

## Project Structure

Flask needs the files in exactly this layout:

```
Blog Website using Flask/
├── main.py
├── requirements.txt
├── README.md
├── templates/
│   ├── header.html
│   ├── footer.html
│   ├── index.html
│   ├── about.html
│   ├── contact.html
│   └── post.html
└── static/
    ├── css/
    │   └── styles.css
    ├── js/
    │   └── scripts.js
    └── assets/
        ├── favicon.ico
        └── img/
            ├── about-bg.jpg
            ├── contact-bg.jpg
            ├── home-bg.jpg
            ├── post-bg.jpg
            └── post-sample-image.jpg
```

## How to Run

You need Python 3, `pip` and an internet connection.

**1. Clone the repository**

```bash
git clone https://github.com/manas-yenegure/python-mini-projects.git
cd python-mini-projects
cd "Blog Website using Flask"
```

**2. Create and activate a virtual environment**

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install the dependencies**

```bash
pip install -r requirements.txt
```

**4. Start the app**

```bash
python main.py
```

**5. Open it in your browser:** http://127.0.0.1:5001

Press `Ctrl + C` to stop the server.

## Pages

| URL | Page |
|---|---|
| `/` | Home (all posts) |
| `/about` | About |
| `/contact` | Contact |
| `/post/<id>` | A single post, for example `/post/1` |

## Troubleshooting

| Problem | Solution |
|---|---|
| `TemplateNotFound` | Check that all HTML files are inside `templates/`. |
| No styling or images | Check the `static/` folder layout shown above. |
| `ModuleNotFoundError` | Activate the virtual environment and run `pip install -r requirements.txt` again. |
| Port 5001 already in use | Change `port=5001` in `main.py`. |
| Error while starting, related to JSON or connection | Check your internet connection and the API URL in `main.py`. |

