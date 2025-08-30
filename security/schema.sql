-- Security & Compliance Tables
-- Uses admin_users, audit_logs from admin/schema.sql

-- Evidence Document Chain Table
CREATE TABLE IF NOT EXISTS evidence_chain (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    action TEXT NOT NULL,
    timestamp INTEGER NOT NULL
);
