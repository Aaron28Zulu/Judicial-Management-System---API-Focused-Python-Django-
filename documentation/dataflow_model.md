# JMS Dataflow Model

## Overview
This dataflow model describes how data moves through the Zambian Judicial Management System (JMS), covering major modules: Registration, Case Management, Court Scheduling, Document Management, Judge/Clerk/Lawyer Management, Public Portal, Notifications, and Workflow Automation.

## Dataflow Diagram (Mermaid)

```mermaid
graph TD
    A[Public Portal] -->|Register| B[Registration Module]
    B -->|Create User| C[User DB]
    C -->|Authenticate| D[JWT Auth]
    D -->|Access| E[Case Management]
    E -->|Create/Update Case| F[Case DB]
    E -->|Assign Parties| G[Party DB]
    E -->|Schedule Hearing| H[Court Scheduling]
    H -->|Create Hearing| I[Hearing DB]
    E -->|Upload Document| J[Document Management]
    J -->|Store Document| K[Document DB]
    E -->|Assign Judge| L[Judge Management]
    L -->|Judge DB| F
    E -->|Assign Clerk| M[Clerk Management]
    M -->|Clerk DB| F
    E -->|Assign Lawyer| N[Lawyer Management]
    N -->|Lawyer DB| G
    E -->|Notify Parties| O[Notifications]
    O -->|Send Notification| P[Notification DB]
    E -->|Log Event| Q[Workflow Automation]
    Q -->|Store Event| R[Workflow DB]
```

## Dataflow Steps
1. User registers via Public Portal; data flows to Registration Module and User DB.
2. User authenticates; JWT token issued for secure access.
3. Authenticated user accesses Case Management to create/update cases.
4. Case Management interacts with Case DB, Party DB, and assigns Judge, Clerk, Lawyer.
5. Court Scheduling creates hearings, stored in Hearing DB.
6. Document Management handles uploads, stored in Document DB.
7. Notifications module sends updates to parties, stored in Notification DB.
8. Workflow Automation logs all events, stored in Workflow DB.

## File Location
- Saved as `documentation/dataflow_model.md` in the JMS workspace.
