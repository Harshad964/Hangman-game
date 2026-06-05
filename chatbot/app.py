from flask import Flask, render_template, request
import sqlite3
from datetime import datetime

app = Flask(__name__)

responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi! Welcome to our chatbot.",
    "course": "We provide Python, Java and Web Development courses.",
    "fees": "Please contact support for fee details.",
    "contact": "You can contact us at support@example.com",
    "bye": "Thank you for visiting. Have a nice day!"
}

def create_table():
    conn = sqlite3.connect("chatbot.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS chats(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT,
        bot_response TEXT,
        date_time TEXT
    )
    """)

    conn.commit()
    conn.close()

def save_chat(user_msg, bot_msg):
    conn = sqlite3.connect("chatbot.db")
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO chats(user_message, bot_response, date_time)
    VALUES(?,?,?)
    """, (user_msg, bot_msg, str(datetime.now())))

    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def home():

    reply = ""

    if request.method == "POST":

        message = request.form["message"].strip().lower()

        reply = responses.get(
            message,
            "Sorry, I don't understand that question."
        )

        save_chat(message, reply)

    return render_template("index.html", reply=reply)

if __name__ == "__main__":
    create_table()
    app.run(debug=True)