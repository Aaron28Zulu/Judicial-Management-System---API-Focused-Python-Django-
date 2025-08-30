# JMS Audit & Logging Module Documentation

## Purpose
Track every important action for transparency and compliance in the Judicial Management System (JMS).

---

## Core Features
- Centralized audit log table (`audit_logs`)
- Logs all key activities: logins, case updates, document downloads, workflow transitions
- Integrates with workflow engine to automatically log case transitions
- Admin dashboard queries for suspicious activity (e.g., clerk accessing unrelated cases)

---

## Database Table
```
audit_logs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    role TEXT,
    action TEXT NOT NULL,
    entity TEXT,
    entity_id INTEGER,
    timestamp INTEGER NOT NULL,
    ip_address TEXT
)
```

---

## API Endpoints & Usage Examples

### Log an Action
```http
POST /audit/log
{
  "user_id": 2,
  "role": "CLERK",
  "action": "accessed case",
  "entity": "case",
  "entity_id": 101
}
```
Response:
{
  "log_id": 123
}

### Query Audit Logs
```http
GET /audit/logs?user=2&case=101&date=2025-08-30
```
Response:
{
  "logs": [ ... ]
}

### Query Suspicious Activity
```http
GET /audit/suspicious
```
Response:
{
  "suspicious_logs": [ ... ]
}

---

## Integration Points
- All modules should call `/audit/log` for key activities (logins, updates, downloads, transitions)
- Workflow engine should log case transitions automatically
- Admin dashboard uses `/audit/suspicious` to monitor for compliance issues

---

## Best Practices
- Log all sensitive and critical actions
- Regularly review suspicious activity queries
- Use audit logs for compliance, investigations, and reporting

---

## Contact & Support
For integration or audit support, contact the JMS development team or refer to `admin/audit.py` for implementation details.
