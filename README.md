# Quote Generator with History

A Flask web application that fetches random quotes from the DummyJSON Quotes API, displays the latest quote, and stores unique quotes in a SQLite history table.

## Features

- Fetches quotes from `https://dummyjson.com/quotes/random`.
- Makes the API request from the Flask backend using `requests` with an 8-second timeout.
- Saves quote text, author, and fetch date/time in SQLite.
- Prevents duplicate quote records using a database uniqueness constraint.
- Displays the latest 10 saved quotes.
- Keeps history after the app is restarted.
- Shows friendly messages if the API is unavailable or times out.
- Responsive layout for desktop and mobile.

## Requirements

- Python 3.9 or newer
- Internet connection when fetching a new quote

## Setup and run

### 1. Extract the project ZIP

Open the extracted `quote_generator_with_history` folder in VS Code.

### 2. Create a virtual environment (recommended)

**Windows PowerShell:**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Flask application

```bash
python app.py
```

### 5. Open the website

Visit this address in your browser:

`http://127.0.0.1:5000`

Press **Find a new quote** to fetch and save a quote.

## Project structure

```text
quote_generator_with_history/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    └── style.css
```

The `quotes.db` SQLite database is created automatically the first time the app runs. It is intentionally excluded from Git so each deployment can create its own database.

## Database

The `quote_history` table contains:
- `id`: unique row identifier
- `quote`: quote text
- `author`: quote author
- `fetched_at`: date and time when the quote was fetched

The `(quote, author)` pair is unique, so a duplicate quote is not stored twice.

## API failure handling

The backend uses an 8-second request timeout. Network errors, timeout errors, and invalid API responses are caught and displayed as friendly messages instead of an error page.

## Screenshot

After running the application, take a screenshot of the browser showing the quote and history, then add it to this README if your internship submission requires a screenshot.

## Deployment note

For a public deployment, use a persistent disk/volume for `quotes.db`; otherwise, some hosting platforms may reset local files when an instance is redeployed. Set a production WSGI server such as Gunicorn as the start command:

```bash
gunicorn app:app
```

Add `gunicorn` to `requirements.txt` before deploying with that command.
# Quote Generator with History

🚀 **Live Demo:** [Click Here to Open Website](https://quote-generator-with-history-0go5.onrender.com/)

💻 **GitHub Repository:** https://github.com/chitteboinavishnupriya/quote-generator-with-history

## Project Description
A Flask-based Quote Generator that fetches random inspirational quotes using an external API and stores unique quotes in SQLite history.

## Technologies Used
- Python
- Flask
- HTML & CSS
- SQLite
- DummyJSON API
