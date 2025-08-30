# Notifications Module - User Guide

---

## Overview
This guide explains how notifications are sent and managed in the Judicial Management System (JMS). Designed for non-technical users.

---

## Key Features
- Receive notifications for key events (case filed, judge assigned, hearing scheduled, document uploaded)
- View notifications by role and case
- Mark notifications as read
- Filter notifications by read status
- All notifications are logged for audit purposes

---

## Typical Workflows

### 1. Receiving Notifications
- When a case is filed, the clerk receives a notification.
- When a judge is assigned, the judge receives a notification.
- When a hearing is scheduled, all parties receive notifications.
- When a document is uploaded, the judge and opposing lawyer receive notifications.

### 2. Viewing Notifications
1. Log in to JMS.
2. Go to the "Notifications" section.
3. View your notifications by role and case.

### 3. Marking Notifications as Read
1. Select a notification.
2. Click "Mark as Read".
3. The notification status updates.

---

## Workflow Diagram
```mermaid
flowchart TD
    A[Start] --> B[Event Occurs]
    B --> C[Notification Created]
    C --> D[User Views Notification]
    D --> E[Mark as Read]
    E --> F[Audit Log]
    F --> G[End]
```

---

## Notes for Users
- Notifications are sent automatically for key events.
- You can filter notifications by read/unread status.
- All notifications are logged for audit and transparency.
- If you need help, contact your system administrator.
