from flask import Flask, request, jsonify, g
import sqlite3
import os

app = Flask(__name__)
# Use env var DATABASE if provided; default to local file for non-Docker runs
DATABASE = os.environ.get(
    "DATABASE",
    os.path.abspath(os.path.join(os.path.dirname(__file__), "db.sqlite3"))
)
FLAG = os.environ.get("FLAG", "FLAG{missing_flag}")

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  username TEXT NOT NULL UNIQUE,
  password TEXT NOT NULL
);
INSERT OR IGNORE INTO users (id, username, password) VALUES
  (1, 'admin', 'supersecret'),
  (2, 'guest', 'guest');
"""

SECRET_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS flags (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  flag TEXT NOT NULL
);
INSERT OR REPLACE INTO flags (id, flag) VALUES (1, ?);
"""

def get_db():
    if "db" not in g:
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row
        g.db = conn
    return g.db

@app.before_request
def init_db():
    db = get_db()
    db.executescript(SCHEMA_SQL)
    db.execute(SECRET_TABLE_SQL, (FLAG,))
    db.commit()

@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

@app.get("/")
def index():
    return jsonify({
        "message": "Welcome to Web SQLi challenge. Find a way to exfiltrate the flag.",
        "hint": "Try querying /login?username=...&password=... or /users?search=...",
        "routes": ["/login", "/users", "/healthz"]
    })

@app.get("/healthz")
def healthz():
    return "ok"

@app.get("/users")
def users_search():
    search = request.args.get("search", "")
    # INTENTIONAL SQLi: direct string interpolation
    sql = f"SELECT id, username FROM users WHERE username LIKE '%{search}%' ORDER BY id"
    try:
        rows = get_db().execute(sql).fetchall()
        return jsonify([{"id": r["id"], "username": r["username"]} for r in rows])
    except Exception as exc:
        return jsonify({"error": str(exc), "sql": sql}), 400

@app.get("/login")
def login():
    username = request.args.get("username", "")
    password = request.args.get("password", "")
    # INTENTIONAL SQLi via tautology payloads
    sql = f"SELECT id FROM users WHERE username = '{username}' AND password = '{password}'"
    try:
        row = get_db().execute(sql).fetchone()
        if row:
            return jsonify({"ok": True, "msg": "Logged in", "note": "But is it secure?"})
        return jsonify({"ok": False, "msg": "Invalid"}), 401
    except Exception as exc:
        return jsonify({"error": str(exc), "sql": sql}), 400

@app.get("/flag")
def flag():
    # Not directly exposed, but reachable via SQL injection on /users using UNION
    # Expected exploitation: inject UNION SELECT 1, flag FROM flags--
    return jsonify({"hint": "The flag is in the database."}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
