from fastapi import FastAPI, Request, HTTPException
import sqlite3
import time

app = FastAPI(title="JMS Audit & Logging API")
DB_PATH = "../db.sqlite3"

# --- DB Helper ---
def get_db():
    return sqlite3.connect(DB_PATH)

# --- Centralized Audit Logging ---
def log_action(user_id, role, action, entity, entity_id, ip_address):
    db = get_db()
    cur = db.cursor()
    cur.execute("INSERT INTO audit_logs (user_id, role, action, entity, entity_id, timestamp, ip_address) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (user_id, role, action, entity, entity_id, int(time.time()), ip_address))
    db.commit()
    return cur.lastrowid

# --- API Endpoints ---
@app.post("/audit/log")
def audit_log(data: dict, request: Request):
    ip_address = request.client.host
    log_id = log_action(
        data["user_id"],
        data["role"],
        data["action"],
        data.get("entity", None),
        data.get("entity_id", None),
        ip_address
    )
    return {"log_id": log_id}

@app.get("/audit/logs")
def get_logs(user: int = None, case: int = None, date: str = None):
    db = get_db()
    cur = db.cursor()
    query = "SELECT * FROM audit_logs WHERE 1=1"
    params = []
    if user:
        query += " AND user_id=?"
        params.append(user)
    if case:
        query += " AND entity='case' AND entity_id=?"
        params.append(case)
    if date:
        query += " AND date(timestamp, 'unixepoch')=?"
        params.append(date)
    query += " ORDER BY timestamp DESC LIMIT 100"
    cur.execute(query, params)
    logs = cur.fetchall()
    return {"logs": logs}

# --- Suspicious Activity Query (Admin Dashboard) ---
@app.get("/audit/suspicious")
def get_suspicious():
    db = get_db()
    cur = db.cursor()
    # Example: clerk accessing unrelated cases
    query = "SELECT * FROM audit_logs WHERE role='CLERK' AND action LIKE '%access%' AND entity='case' ORDER BY timestamp DESC LIMIT 50"
    cur.execute(query)
    logs = cur.fetchall()
    return {"suspicious_logs": logs}
