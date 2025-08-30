from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.responses import JSONResponse
import sqlite3
import jwt
import time
import base64
from cryptography.fernet import Fernet

app = FastAPI(title="JMS Security & Compliance API")
DB_PATH = "../db.sqlite3"
JWT_SECRET = "supersecretkey"
FERNET_KEY = Fernet.generate_key()
fernet = Fernet(FERNET_KEY)

ROLES = ["ADMIN", "JUDGE", "CLERK", "LAWYER", "LAW_FIRM_ADMIN", "PUBLIC"]
PERMISSIONS = {
    "ADMIN": ["assign_role", "delete_user_data", "encrypt_data", "view_all"],
    "JUDGE": ["assign_ruling", "view_cases"],
    "CLERK": ["schedule_hearing", "view_cases"],
    "LAWYER": ["file_case", "view_cases"],
    "LAW_FIRM_ADMIN": ["manage_lawfirm", "view_cases"],
    "PUBLIC": ["view_public"]
}

# --- DB Helper ---
def get_db():
    return sqlite3.connect(DB_PATH)

# --- JWT Auth ---
def create_jwt(user_id, role):
    payload = {
        "user_id": user_id,
        "role": role,
        "permissions": PERMISSIONS.get(role, []),
        "exp": int(time.time()) + 3600
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")
    return token

def verify_jwt(token):
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        return payload
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

# --- API Endpoints ---
@app.post("/auth/login")
def login(data: dict):
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT id, role FROM admin_users WHERE username=? AND status='active'", (data["username"],))
    user = cur.fetchone()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_jwt(user[0], user[1])
    refresh_token = base64.b64encode(f"{user[0]}:{user[1]}:{int(time.time())}".encode()).decode()
    return {"access_token": token, "refresh_token": refresh_token}

@app.post("/auth/refresh")
def refresh(data: dict):
    # For demo, just re-issue token
    try:
        user_id, role, _ = base64.b64decode(data["refresh_token"]).decode().split(":")
        token = create_jwt(user_id, role)
        return {"access_token": token}
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

@app.get("/security/roles")
def get_roles():
    return {"roles": ROLES, "permissions": PERMISSIONS}

@app.post("/security/assign-role/{user_id}")
def assign_role(user_id: int, data: dict):
    db = get_db()
    cur = db.cursor()
    role = data["role"]
    if role not in ROLES:
        raise HTTPException(status_code=400, detail="Invalid role")
    cur.execute("UPDATE admin_users SET role=? WHERE id=?", (role, user_id))
    db.commit()
    return {"assigned": role}

@app.post("/security/encrypt")
def encrypt_demo(data: dict):
    plaintext = data["value"]
    encrypted = fernet.encrypt(plaintext.encode()).decode()
    return {"encrypted": encrypted}

@app.delete("/security/user-data/{user_id}")
def delete_user_data(user_id: int):
    db = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM admin_users WHERE id=?", (user_id,))
    db.commit()
    return {"deleted": user_id}

# --- Evidence Document Marking & Chain-of-Custody ---
@app.post("/security/evidence/mark")
def mark_evidence(data: dict):
    db = get_db()
    cur = db.cursor()
    cur.execute("INSERT INTO audit_logs (user_id, action, timestamp) VALUES (?, ?, ?)", (data["user_id"], f"Marked evidence doc {data['doc_id']}", int(time.time())))
    db.commit()
    return {"marked": data["doc_id"]}

@app.post("/security/evidence/chain")
def chain_of_custody(data: dict):
    db = get_db()
    cur = db.cursor()
    cur.execute("INSERT INTO audit_logs (user_id, action, timestamp) VALUES (?, ?, ?)", (data["user_id"], f"Chain-of-custody for doc {data['doc_id']}: {data['action']}", int(time.time())))
    db.commit()
    return {"logged": data["action"]}

# --- Error Handling ---
@app.exception_handler(Exception)
def handle_exception(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"error": str(exc)})
