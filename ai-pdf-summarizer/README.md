# AI PDF Summarizer

A Python web app that reads an uploaded PDF and summarizes it using Google's Gemini API.

## Features

- Upload any text-based PDF from the browser
- Three summary styles: 5 sentences, bullet points or detailed
- Tries a second model if the first one fails
- Clear messages for scanned PDFs and errors
- Download the summary as a text file
- Custom header and light theme

## Tech stack

- Python and Streamlit for the app and interface
- Google Gemini API for the summaries
- pypdf for text extraction
- python-dotenv to load the API key

## How it works

1. You upload a PDF and choose a style.
2. The text is extracted page by page.
3. The text and instruction are sent to Gemini.
4. The summary appears on the page.

## Project structure

```
ai-pdf-summarizer/
├── .streamlit/
│   └── config.toml
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/manas-yenegure/python-mini-projects.git
   cd python-mini-projects
   cd "ai pdf summarizer"
   ```

2. Install dependencies
   ```bash
   python -m pip install -r requirements.txt
   ```

3. Create a `.env` file in this folder
   ```
   GEMINI_API_KEY=your_key
   ```
   Get a key from [Google AI Studio](https://aistudio.google.com).

## Usage

```bash
python -m streamlit run main.py
```

Open `http://localhost:8501`, upload a PDF, choose a summary style and click **Summarize**. You can download the result as a text file.

## Key Points

- Scanned (image-only) PDFs aren't supported.
- Only the first 30,000 characters are summarized.
- The Gemini model can be busy, so the app tries a second model if the first fails.
- AI summaries can contain mistakes.
- Don't upload private or confidential documents.
- Never commit your `.env`. It's already in `.gitignore`.
