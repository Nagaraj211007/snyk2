from flask import Flask, request
import sqlite3
import os

app = Flask(__name__)

DATABASE = 'users.db'

# --- Vulnerability 1: Insecure database initialization (no authentication, no hashing)
def init_db():
    if not os.path.exists(DATABASE):
        conn = sqlite3.connect(DATABASE)
        c = conn.cursor()
        c.execute('''CREATE TABLE users (username TEXT, password TEXT)''')
        c.execute("INSERT INTO users VALUES ('admin', 'password123')")  # Plaintext password
        conn.commit()
        conn.close()

# --- Vulnerability 2: SQL Injection
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    print(f"[DEBUG] Executing query: {query}")
    c.execute(query)
    result = c.fetchone()
    conn.close()

    if result:
        return "Login successful!"
    else:
        return "Login failed."

# --- Vulnerability 3: No input validation
@app.route('/echo', methods=['GET'])
def echo():
    msg = request.args.get('msg', '')
    return f"You said: {msg}"  # Reflects input directly without sanitization (XSS risk in real browsers)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
