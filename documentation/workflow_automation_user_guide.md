# Workflow Automation Module - User Guide

---

## Overview
This guide explains how workflow events are automatically triggered and logged in the Judicial Management System (JMS). Designed for non-technical users and administrators.

---

## Key Features
- Automatic logging of key case events (case filed, judge assigned, hearing scheduled, document uploaded, ruling added)
- Manual event triggering for administrators
- Notifications sent to relevant parties for each event
- View workflow event history for any case

---

## Typical Workflows

### 1. Automatic Event Logging
- When a lawyer files a case, a workflow event is logged and the clerk is notified.
- When a clerk assigns a judge, a workflow event is logged and the judge is notified.
- When a hearing is scheduled, a workflow event is logged and all parties are notified.
- When a document is uploaded, a workflow event is logged and the judge/opposing lawyer are notified.
- When a ruling is added, a workflow event is logged.

### 2. Viewing Workflow Events
1. Log in to JMS.
2. Go to the relevant case.
3. Click "Workflow Events" to see the event history.

### 3. Manually Triggering an Event (Admin Only)
1. Go to the "Workflow Automation" section.
2. Click "Trigger Event" and select the event type.
3. Enter details and submit.

---

## Workflow Diagram
```mermaid
flowchart TD
    A[Start] --> B[Case Filed]
    B --> C[Clerk Assigned Judge]
    C --> D[Hearing Scheduled]
    D --> E[Document Uploaded]
    E --> F[Ruling Added]
    F --> G[Notifications Sent]
    G --> H[Event Logged]
    H --> I[End]
```

---

## Notes for Users
- All workflow events are logged for audit and transparency.
- Notifications are sent automatically for each event.
- Only administrators can manually trigger workflow events.
- If you need help, contact your system administrator.
