from datetime import datetime, timezone
import sqlite3

import requests
from flask import Flask, flash, redirect, render_template, url_for

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DATABASE = "quotes.db"
QUOTE_API_URL = "https://dummyjson.com/quotes/random"
REQUEST_TIMEOUT = 8


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS quote_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quote TEXT NOT NULL,
                author TEXT NOT NULL,
                fetched_at TEXT NOT NULL,
                UNIQUE(quote, author)
            )
        """)
        connection.commit()


def fetch_random_quote():
    """Fetch one quote from the external API with a strict timeout."""
    response = requests.get(QUOTE_API_URL, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    data = response.json()

    quote = data.get("quote")
    author = data.get("author", "Unknown")

    if not isinstance(quote, str) or not quote.strip():
        raise ValueError("The quote service returned an invalid response.")

    return quote.strip(), (author or "Unknown").strip()


def save_quote(quote, author):
    fetched_at = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S")
    with get_db_connection() as connection:
        cursor = connection.execute(
            """INSERT OR IGNORE INTO quote_history (quote, author, fetched_at)
               VALUES (?, ?, ?)""",
            (quote, author, fetched_at),
        )
        connection.commit()
        return cursor.rowcount == 1


@app.route("/", methods=["GET"])
def index():
    with get_db_connection() as connection:
        history = connection.execute(
            """SELECT quote, author, fetched_at
               FROM quote_history
               ORDER BY id DESC
               LIMIT 10"""
        ).fetchall()

    latest = history[0] if history else None
    return render_template("index.html", latest=latest, history=history)


@app.route("/new-quote", methods=["POST"])
def new_quote():
    try:
        quote, author = fetch_random_quote()
        was_saved = save_quote(quote, author)
        if was_saved:
            flash("A new quote was fetched and saved to your history.", "success")
        else:
            flash("You have already saved this quote. It was not added again.", "info")
    except requests.exceptions.Timeout:
        flash("The quote service took too long to respond. Please try again.", "error")
    except requests.exceptions.RequestException:
        flash("The quote service is temporarily unavailable. Please try again later.", "error")
    except (ValueError, TypeError):
        flash("We couldn't read a valid quote from the service. Please try again.", "error")

    return redirect(url_for("index"))


@app.route("/health")
def health():
    return {"status": "ok"}


init_db()

if __name__ == "__main__":
    app.run(debug=True)
