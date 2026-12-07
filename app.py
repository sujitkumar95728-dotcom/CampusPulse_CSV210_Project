import os, sqlite3, time
from flask import Flask, request, jsonify, render_template
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
DB_PATH = os.getenv("DB_PATH", "campuspulse.db")
REQUESTS = Counter("campuspulse_http_requests_total", "Total HTTP requests", ["method", "endpoint", "status"])
LATENCY = Histogram("campuspulse_request_duration_seconds", "Request duration")

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student TEXT NOT NULL,
            location TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")

@app.before_request
def start_timer():
    request.start_time = time.time()

@app.after_request
def record_metrics(response):
    duration = time.time() - getattr(request, "start_time", time.time())
    LATENCY.observe(duration)
    REQUESTS.labels(request.method, request.endpoint or "unknown", response.status_code).inc()
    return response

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/issues", methods=["GET", "POST"])
def issues():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        required = ["student", "location", "description"]
        if any(not str(data.get(k, "")).strip() for k in required):
            return jsonify(error="student, location and description are required"), 400
        with connect() as db:
            cur = db.execute(
                "INSERT INTO issues(student, location, description) VALUES (?, ?, ?)",
                tuple(str(data[k]).strip() for k in required)
            )
            issue_id = cur.lastrowid
        return jsonify(id=issue_id, message="Issue submitted", status="Pending"), 201

    with connect() as db:
        rows = db.execute("SELECT * FROM issues ORDER BY id DESC").fetchall()
    return jsonify([dict(row) for row in rows])

@app.route("/api/issues/<int:issue_id>", methods=["PATCH", "DELETE"])
def issue_detail(issue_id):
    if request.method == "PATCH":
        data = request.get_json(silent=True) or {}
        status = data.get("status")
        if status not in ["Pending", "In Progress", "Resolved"]:
            return jsonify(error="status must be Pending, In Progress or Resolved"), 400
        with connect() as db:
            cur = db.execute("UPDATE issues SET status=? WHERE id=?", (status, issue_id))
        if cur.rowcount == 0:
            return jsonify(error="issue not found"), 404
        return jsonify(message="Status updated", id=issue_id, status=status)

    with connect() as db:
        cur = db.execute("DELETE FROM issues WHERE id=?", (issue_id,))
    if cur.rowcount == 0:
        return jsonify(error="issue not found"), 404
    return jsonify(message="Issue deleted", id=issue_id)

@app.route("/health")
def health():
    try:
        with connect() as db:
            db.execute("SELECT 1")
        return jsonify(status="healthy", database="connected"), 200
    except Exception:
        return jsonify(status="unhealthy", database="disconnected"), 503

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
