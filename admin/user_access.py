from fastapi import FastAPI, HTTPException, Request
import sqlite3
import time

app = FastAPI(title="JMS Admin User & Access Management API")
DB_PATH = "../db.sqlite3"

def get_db():
    return sqlite3.connect(DB_PATH)

# --- User CRUD ---
@app.post("/admin/users")
def create_user(data: dict):
    db = get_db()
    cur = db.cursor()
    cur.execute("INSERT INTO admin_users (username, role, status) VALUES (?, ?, ?)", (data["username"], data["role"], data.get("status", "active")))
    db.commit()
    return {"user_id": cur.lastrowid}

@app.put("/admin/users/{user_id}")
def update_user(user_id: int, data: dict):
    db = get_db()
    cur = db.cursor()
    cur.execute("UPDATE admin_users SET username=?, role=?, status=? WHERE id=?", (data["username"], data["role"], data.get("status", "active"), user_id))
    db.commit()
    return {"updated": cur.rowcount}

@app.delete("/admin/users/{user_id}")
def delete_user(user_id: int):
    db = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM admin_users WHERE id=?", (user_id,))
    db.commit()
    return {"deleted": cur.rowcount}

# --- Court CRUD ---
@app.post("/admin/courts")
def create_court(data: dict):
    db = get_db()
    cur = db.cursor()
    cur.execute("INSERT INTO courts (name, location) VALUES (?, ?)", (data["name"], data["location"]))
    db.commit()
    return {"court_id": cur.lastrowid}

# --- Suspend/Reactivate User ---
@app.put("/admin/users/{user_id}/suspend")
def suspend_user(user_id: int):
    db = get_db()
    cur = db.cursor()
    cur.execute("UPDATE admin_users SET status='suspended' WHERE id=?", (user_id,))
    db.commit()
    return {"suspended": cur.rowcount}

@app.put("/admin/users/{user_id}/reactivate")
def reactivate_user(user_id: int):
    db = get_db()
    cur = db.cursor()
    cur.execute("UPDATE admin_users SET status='active' WHERE id=?", (user_id,))
    db.commit()
    return {"reactivated": cur.rowcount}

# --- Assign Role & Permissions ---
@app.post("/admin/users/{user_id}/assign-role")
def assign_role(user_id: int, data: dict):
    db = get_db()
    cur = db.cursor()
    role = data["role"]
    cur.execute("UPDATE admin_users SET role=? WHERE id=?", (role, user_id))
    db.commit()
    return {"assigned": role}

# --- Sync with LAZ API (Mock) ---
@app.post("/admin/laz/sync")
def laz_sync():
    # For demo, just log the sync event
    db = get_db()
    cur = db.cursor()
    cur.execute("INSERT INTO audit_logs (user_id, role, action, entity, entity_id, timestamp, ip_address) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (0, 'ADMIN', 'LAZ registry sync', 'laz', None, int(time.time()), '127.0.0.1'))
    db.commit()
    return {"sync": "completed"}