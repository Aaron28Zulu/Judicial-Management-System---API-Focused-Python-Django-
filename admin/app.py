from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import sqlite3
import time
import csv

app = FastAPI(title="JMS Integrated Admin API")
DB_PATH = "../db.sqlite3"

def get_db():
    return sqlite3.connect(DB_PATH)

# --- Business Logic ---
class AdminDB:
    def __init__(self):
        self.conn = get_db()
        self.cur = self.conn.cursor()

    # User & Role Management
    def create_user(self, username, role, status):
        self.cur.execute("INSERT INTO admin_users (username, role, status) VALUES (?, ?, ?)", (username, role, status))
        self.conn.commit()
        return self.cur.lastrowid

    def update_user(self, user_id, username, role, status):
        self.cur.execute("UPDATE admin_users SET username=?, role=?, status=? WHERE id=?", (username, role, status, user_id))
        self.conn.commit()
        return self.cur.rowcount

    def delete_user(self, user_id):
        self.cur.execute("DELETE FROM admin_users WHERE id=?", (user_id,))
        self.conn.commit()
        return self.cur.rowcount

    def suspend_user(self, user_id):
        self.cur.execute("UPDATE admin_users SET status='suspended' WHERE id=?", (user_id,))
        self.conn.commit()
        return self.cur.rowcount

    def reactivate_user(self, user_id):
        self.cur.execute("UPDATE admin_users SET status='active' WHERE id=?", (user_id,))
        self.conn.commit()
        return self.cur.rowcount

    # Courts Management
    def add_court(self, name, location):
        self.cur.execute("INSERT INTO courts (name, location) VALUES (?, ?)", (name, location))
        self.conn.commit()
        return self.cur.lastrowid

    def update_court(self, court_id, name, location):
        self.cur.execute("UPDATE courts SET name=?, location=? WHERE id=?", (name, location, court_id))
        self.conn.commit()
        return self.cur.rowcount

    def remove_court(self, court_id):
        self.cur.execute("DELETE FROM courts WHERE id=?", (court_id,))
        self.conn.commit()
        return self.cur.rowcount

    def link_judge_clerk(self, court_id, user_id, role):
        self.cur.execute("INSERT INTO audit_logs (user_id, action, timestamp) VALUES (?, ?, ?)", (user_id, f"linked as {role} to court {court_id}", int(time.time())))
        self.conn.commit()
        return self.cur.lastrowid

    # System Monitoring
    def get_system_health(self):
        try:
            self.cur.execute("SELECT 1")
            db_status = "OK"
        except Exception:
            db_status = "ERROR"
        uptime = int(time.time())
        return {"db_status": db_status, "uptime": uptime}

    def get_active_cases(self):
        self.cur.execute("SELECT COUNT(*) FROM cases WHERE status='active'")
        return self.cur.fetchone()[0]

    def get_scheduled_hearings(self):
        self.cur.execute("SELECT COUNT(*) FROM hearings WHERE date >= date('now')")
        return self.cur.fetchone()[0]

    # Audit & Compliance
    def log_activity(self, user_id, action):
        self.cur.execute("INSERT INTO audit_logs (user_id, action, timestamp) VALUES (?, ?, ?)", (user_id, action, int(time.time())))
        self.conn.commit()
        return self.cur.lastrowid

    def get_audit_logs(self):
        self.cur.execute("SELECT * FROM audit_logs ORDER BY timestamp DESC LIMIT 100")
        return self.cur.fetchall()

    # Reporting & Analytics
    def get_case_stats(self, court=None, judge=None, lawfirm=None, start=None, end=None):
        query = "SELECT COUNT(*) FROM cases WHERE 1=1"
        params = []
        if court:
            query += " AND court_id=?"
            params.append(court)
        if judge:
            query += " AND judge_id=?"
            params.append(judge)
        if lawfirm:
            query += " AND lawfirm_id=?"
            params.append(lawfirm)
        if start:
            query += " AND created_at>=?"
            params.append(start)
        if end:
            query += " AND created_at<=?"
            params.append(end)
        self.cur.execute(query, params)
        return self.cur.fetchone()[0]

    def export_case_stats_csv(self):
        self.cur.execute("SELECT * FROM cases")
        rows = self.cur.fetchall()
        header = [d[0] for d in self.cur.description]
        with open("cases_export.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(rows)
        return "cases_export.csv"

    # Security Controls
    def get_config(self, key):
        self.cur.execute("SELECT value FROM system_config WHERE key=?", (key,))
        result = self.cur.fetchone()
        return result[0] if result else None

    def set_config(self, key, value):
        self.cur.execute("INSERT OR REPLACE INTO system_config (id, key, value) VALUES ((SELECT id FROM system_config WHERE key=?), ?, ?)", (key, key, value))
        self.conn.commit()
        return self.cur.rowcount

    def review_suspicious(self):
        self.cur.execute("SELECT * FROM audit_logs WHERE action LIKE '%suspicious%' ORDER BY timestamp DESC LIMIT 50")
        return self.cur.fetchall()

# --- API Endpoints ---
@app.post("/admin/users")
def create_user(data: dict):
    db = AdminDB()
    user_id = db.create_user(data["username"], data["role"], data.get("status", "active"))
    return {"user_id": user_id}

@app.put("/admin/users/{user_id}")
def update_user(user_id: int, data: dict):
    db = AdminDB()
    count = db.update_user(user_id, data["username"], data["role"], data.get("status", "active"))
    return {"updated": count}

@app.delete("/admin/users/{user_id}")
def delete_user(user_id: int):
    db = AdminDB()
    count = db.delete_user(user_id)
    return {"deleted": count}

@app.post("/admin/users/{user_id}/suspend")
def suspend_user(user_id: int):
    db = AdminDB()
    count = db.suspend_user(user_id)
    return {"suspended": count}

@app.post("/admin/users/{user_id}/reactivate")
def reactivate_user(user_id: int):
    db = AdminDB()
    count = db.reactivate_user(user_id)
    return {"reactivated": count}

@app.post("/admin/courts")
def add_court(data: dict):
    db = AdminDB()
    court_id = db.add_court(data["name"], data["location"])
    return {"court_id": court_id}

@app.put("/admin/courts/{court_id}")
def update_court(court_id: int, data: dict):
    db = AdminDB()
    count = db.update_court(court_id, data["name"], data["location"])
    return {"updated": count}

@app.delete("/admin/courts/{court_id}")
def remove_court(court_id: int):
    db = AdminDB()
    count = db.remove_court(court_id)
    return {"deleted": count}

@app.post("/admin/courts/{court_id}/link")
def link_judge_clerk(court_id: int, data: dict):
    db = AdminDB()
    link_id = db.link_judge_clerk(court_id, data["user_id"], data["role"])
    return {"link_id": link_id}

@app.get("/admin/system/health")
def system_health():
    db = AdminDB()
    return db.get_system_health()

@app.get("/admin/system/monitor")
def system_monitor():
    db = AdminDB()
    return {
        "active_cases": db.get_active_cases(),
        "scheduled_hearings": db.get_scheduled_hearings()
    }

@app.get("/admin/audit")
def get_audit():
    db = AdminDB()
    logs = db.get_audit_logs()
    return {"logs": logs}

@app.get("/admin/reports")
def get_reports(court: int = None, judge: int = None, lawfirm: int = None, start: str = None, end: str = None):
    db = AdminDB()
    stats = db.get_case_stats(court, judge, lawfirm, start, end)
    return {"case_count": stats}

@app.get("/admin/reports/export")
def export_reports():
    db = AdminDB()
    path = db.export_case_stats_csv()
    return {"csv_path": path}

@app.get("/admin/security/config")
def get_security_config(key: str):
    db = AdminDB()
    value = db.get_config(key)
    return {"key": key, "value": value}

@app.post("/admin/security/config")
def set_security_config(data: dict):
    db = AdminDB()
    count = db.set_config(data["key"], data["value"])
    return {"updated": count}

@app.get("/admin/security/suspicious")
def review_suspicious():
    db = AdminDB()
    logs = db.review_suspicious()
    return {"suspicious_logs": logs}

# --- Error Handling ---
@app.exception_handler(Exception)
def handle_exception(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"error": str(exc)})

# --- Mock Data Insertion ---
@app.post("/admin/mockdata")
def insert_mock_data():
    db = AdminDB()
    db.cur.execute("INSERT INTO admin_users (username, role, status) VALUES ('admin', 'superadmin', 'active')")
    db.cur.execute("INSERT INTO courts (name, location) VALUES ('Lusaka High Court', 'Lusaka')")
    db.cur.execute("INSERT INTO system_config (key, value) VALUES ('password_policy', 'strong')")
    db.conn.commit()
    return {"mock": "inserted"}
