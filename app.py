from flask import Flask, render_template, request, redirect, session, url_for, jsonify
import sqlite3
import bcrypt

app = Flask(__name__)
app.secret_key = "college_project_secret"

# ---------- Database Initialization ----------
def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # Login users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)

    # Demo login user
    cursor.execute("""
        INSERT OR IGNORE INTO users (username, password)
        VALUES ('admin', 'admin123')
    """)

    # Password hash logs (ANALYSIS ONLY)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS password_hash_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            password_hash TEXT NOT NULL,
            analyzed_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

# Call once at startup
init_db()

# ---------- Routes ----------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (u, p)
        )
        user = cursor.fetchone()
        conn.close()

        if user:
            session["user"] = u
            return redirect("/dashboard")
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    return render_template("dashboard.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# ---------- Store Hashed Password (Analysis Only) ----------
@app.route("/store-hash", methods=["POST"])
def store_hash():
    print("STORE-HASH ROUTE HIT")   # 👈 ADD THIS

    data = request.get_json()
    password = data.get("password")

    if not password:
        print("NO PASSWORD RECEIVED")
        return jsonify({"status": "error"}), 400

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO password_hash_logs (password_hash) VALUES (?)",
        (hashed.decode(),)
    )
    conn.commit()
    conn.close()

    print("HASH STORED")  # 👈 ADD THIS
    return jsonify({"status": "stored"})

if __name__ == "__main__":
    app.run(debug=True)
print("APP.PY IS RUNNING")
