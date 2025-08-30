# JMS Security & Compliance Module Documentation

## Purpose
Ensures proper role separation, secure access, and compliance with judicial data handling rules for the Judicial Management System (JMS).

---

## Core Features

### 1. Role-Based Access Control (RBAC)
- **Roles:** ADMIN, JUDGE, CLERK, LAWYER, LAW_FIRM_ADMIN, PUBLIC
- **Permissions:**
  - ADMIN: assign roles, delete user data, encrypt data, view all
  - JUDGE: assign rulings, view cases
  - CLERK: schedule hearings, view cases
  - LAWYER: file cases, view cases
  - LAW_FIRM_ADMIN: manage law firm, view cases
  - PUBLIC: view public records

### 2. Authentication / Authorization
- JWT-based authentication (access + refresh tokens)
- Token scopes aligned with RBAC permissions

### 3. Data Security
- AES/Fernet encryption for sensitive fields
- Encrypted document storage (keys managed at app layer)

### 4. Compliance Hooks
- GDPR-like data retention and deletion endpoints
- Evidence document marking and chain-of-custody logging

---

## API Endpoints & Usage Examples

### Authentication
```http
POST /auth/login
{
  "username": "admin1"
}
```
Response:
{
  "access_token": "...",
  "refresh_token": "..."
}

POST /auth/refresh
{
  "refresh_token": "..."
}
```

### RBAC & Role Assignment
```http
GET /security/roles
```
Response:
{
  "roles": [...],
  "permissions": {...}
}

POST /security/assign-role/2
{
  "role": "JUDGE"
}
```

### Data Security
```http
POST /security/encrypt
{
  "value": "Sensitive Info"
}
```
Response:
{
  "encrypted": "..."
}

### GDPR-style Data Deletion
```http
DELETE /security/user-data/2
```
Response:
{
  "deleted": 2
}

### Evidence Document Marking & Chain-of-Custody
```http
POST /security/evidence/mark
{
  "user_id": 2,
  "doc_id": 101
}
```
Response:
{
  "marked": 101
}

POST /security/evidence/chain
{
  "user_id": 2,
  "doc_id": 101,
  "action": "Transferred to Judge"
}
```
Response:
{
  "logged": "Transferred to Judge"
}

---

## Integration Points
- Works with `admin_users` and `audit_logs` tables from the Admin Module.
- Evidence chain-of-custody logs are stored in `evidence_chain` table.
- JWT tokens are used for secure access across all JMS modules.
- Role assignment and permission checks are enforced at API and business logic layers.

---

## Best Practices
- Use strong keys for encryption and rotate regularly.
- Validate user roles and permissions before granting access.
- Log all sensitive actions for audit and compliance.
- Regularly review chain-of-custody and deletion logs for compliance.

---

## Contact & Support
For integration or security support, contact the JMS development team or refer to `security/app.py` for implementation details.
