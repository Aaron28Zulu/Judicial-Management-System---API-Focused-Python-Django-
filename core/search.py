from fastapi import FastAPI, Query
import sqlite3

app = FastAPI(title="JMS Search & Indexing API")
DB_PATH = "../db.sqlite3"

# --- DB Helper ---
def get_db():
    return sqlite3.connect(DB_PATH)

# --- Case Search ---
@app.get("/search/cases")
def search_cases(q: str = Query(...)):
    db = get_db()
    cur = db.cursor()
    query = '''SELECT * FROM cases WHERE case_id LIKE ? OR title LIKE ? OR status LIKE ? OR court_id IN (SELECT court_id FROM courts WHERE name LIKE ?) OR case_id IN (SELECT case_id FROM caseparty WHERE party_name LIKE ? OR lawyer_id IN (SELECT lawyer_id FROM lawyers WHERE name LIKE ?))'''
    like_q = f"%{q}%"
    cur.execute(query, (like_q, like_q, like_q, like_q, like_q, like_q))
    results = cur.fetchall()
    return {"cases": results}

# --- Document Search ---
@app.get("/search/documents")
def search_documents(q: str = Query(...)):
    db = get_db()
    cur = db.cursor()
    query = '''SELECT * FROM documents WHERE document_id LIKE ? OR document_type LIKE ? OR title LIKE ? OR case_id LIKE ? OR uploaded_by IN (SELECT user_id FROM admin_users WHERE username LIKE ?)'''
    like_q = f"%{q}%"
    cur.execute(query, (like_q, like_q, like_q, like_q, like_q))
    results = cur.fetchall()
    return {"documents": results}

# --- Lawyer Search ---
@app.get("/search/lawyers")
def search_lawyers(reg_no: str = Query(None), q: str = Query(None)):
    db = get_db()
    cur = db.cursor()
    if reg_no:
        cur.execute("SELECT * FROM lawyers WHERE laz_registration_number=?", (reg_no,))
        results = cur.fetchall()
    elif q:
        like_q = f"%{q}%"
        cur.execute("SELECT * FROM lawyers WHERE name LIKE ? OR laz_registration_number LIKE ?", (like_q, like_q))
        results = cur.fetchall()
    else:
        results = []
    return {"lawyers": results}

# --- Law Firm Search ---
@app.get("/search/firms")
def search_firms(q: str = Query(...)):
    db = get_db()
    cur = db.cursor()
    query = "SELECT * FROM lawfirms WHERE name LIKE ? OR address LIKE ?"
    like_q = f"%{q}%"
    cur.execute(query, (like_q, like_q))
    results = cur.fetchall()
    return {"firms": results}

# --- Full-Text Search (FTS5) for Documents ---
@app.get("/search/documents/fulltext")
def fulltext_search_documents(q: str = Query(...)):
    db = get_db()
    cur = db.cursor()
    query = "SELECT * FROM document_fts WHERE document_fts MATCH ?"
    cur.execute(query, (q,))
    results = cur.fetchall()
    return {"documents": results}
