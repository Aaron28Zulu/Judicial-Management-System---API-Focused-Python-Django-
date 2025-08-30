# JMS Admin Module Integration & API Usage Guide

## Overview
This guide describes integration points and API usage examples for the JMS Admin Module, ensuring seamless operation with all other system modules as depicted in the system world-view.

---

## Integration Points

### 1. Registration & User Management
- **Purpose:** Centralized creation, update, suspension, and role assignment for all system users (judges, clerks, lawyers, law firms, citizens).
- **Integration:** Registration module calls `/admin/users` to create users and `/admin/users/{id}` to update or delete users. Role assignment ensures correct access in Case Management, Scheduling, and Document Management.

### 2. Courts Management
- **Purpose:** Manage courts and link staff.
- **Integration:** Court Scheduling and Case Management modules reference courts created via `/admin/courts`. Linking judges/clerk to courts via `/admin/courts/{court_id}/link` ensures correct assignment in hearings and cases.

### 3. System Monitoring
- **Purpose:** Monitor system health, active cases, and scheduled hearings.
- **Integration:** All modules can query `/admin/system/health` and `/admin/system/monitor` for real-time status, supporting dashboards and automated alerts.

### 4. Audit & Compliance
- **Purpose:** Record and review all user/system activities for security and compliance.
- **Integration:** Modules log actions via `/admin/audit` and can query logs for compliance checks and suspicious activity reviews.

### 5. Reporting & Analytics
- **Purpose:** Provide case statistics, performance metrics, and exportable reports.
- **Integration:** Reporting modules and dashboards use `/admin/reports` and `/admin/reports/export` for analytics and data export.

### 6. Security Controls
- **Purpose:** Manage password policies, session rules, and review suspicious activities.
- **Integration:** Security module updates and queries config via `/admin/security/config` and reviews logs via `/admin/security/suspicious`.

---

## API Usage Examples

### User Management
```http
POST /admin/users
{
  "username": "jjudge1",
  "role": "judge",
  "status": "active"
}
```

```http
PUT /admin/users/1
{
  "username": "jjudge1",
  "role": "senior_judge",
  "status": "active"
}
```

```http
DELETE /admin/users/1
```

### Courts Management
```http
POST /admin/courts
{
  "name": "Lusaka High Court",
  "location": "Lusaka"
}
```

```http
POST /admin/courts/1/link
{
  "user_id": 2,
  "role": "clerk"
}
```

### System Monitoring
```http
GET /admin/system/health
```

```http
GET /admin/system/monitor
```

### Audit & Compliance
```http
GET /admin/audit
```

### Reporting & Analytics
```http
GET /admin/reports?court=1&start=2025-01-01&end=2025-08-30
```

```http
GET /admin/reports/export
```

### Security Controls
```http
GET /admin/security/config?key=password_policy
```

```http
POST /admin/security/config
{
  "key": "session_expiry",
  "value": "30m"
}
```

```http
GET /admin/security/suspicious
```

---

## Best Practices
- Always validate input data before calling admin endpoints.
- Use role-based access checks in your modules before performing admin actions.
- Log all critical actions for audit and compliance.
- Regularly review system health and suspicious activity endpoints.
- Export and backup reports for compliance and analytics.

---

## Contact & Support
For further integration support, contact the JMS development team or refer to the full API documentation in `admin/app.py`.
