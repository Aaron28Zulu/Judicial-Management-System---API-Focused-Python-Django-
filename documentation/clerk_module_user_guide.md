# Clerk Module - User Guide

---

## Overview
This guide explains how clerks use the JMS to review cases, assign judges, link lawyers, and schedule hearings. Designed for non-technical users.

---

## Key Features
- Review new cases submitted by lawyers
- Assign judges to cases
- Link defendant lawyers to cases
- Schedule hearings
- View all cases in the system
- All actions are logged for audit purposes

---

## Typical Workflows

### 1. Reviewing Cases
1. Log in as Clerk.
2. Go to "Cases for Review".
3. View case details, parties, and documents.

### 2. Assigning a Judge
1. Select a case.
2. Click "Assign Judge" and choose from the list.
3. Confirm assignment.

### 3. Linking Defendant Lawyer
1. Select a case.
2. Click "Assign Defendant Lawyer" and choose from the list.
3. Confirm assignment.

### 4. Scheduling a Hearing
1. Select a case.
2. Click "Schedule Hearing" and enter date, time, and courtroom.
3. Confirm scheduling.

---

## Workflow Diagram
```mermaid
flowchart TD
    A[Start] --> B[Login as Clerk]
    B --> C[Review Cases]
    C --> D[Assign Judge]
    D --> E[Assign Defendant Lawyer]
    E --> F[Schedule Hearing]
    F --> G[Audit Log]
    G --> H[End]
```

---

## Notes for Users
- Only clerks can perform these actions.
- All assignments and scheduling are logged for security and audit.
- If you need help, contact your system administrator.
