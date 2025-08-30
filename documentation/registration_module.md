# Registration Module Documentation

## Overview
This module allows registration and management of Courts, Judges, Clerks, Law Firms, Lawyers, and Litigants via REST API endpoints. All endpoints require JWT authentication.

## Entities & Fields
- **Courts:** court_id, name, level, jurisdiction, location, contact_info
- **Judges:** judge_id, full_name, specialization, assigned_court (FK Courts)
- **Clerks:** clerk_id, full_name, role, assigned_court (FK Courts)
- **LawFirms:** firm_id, firm_name, registration_number, address, contact_info
- **Lawyers:** lawyer_id, full_name, bar_number, specialization, law_firm (nullable FK LawFirms)
- **Litigants:** litigant_id, name, national_id, contact_info

## API Endpoints
- `/api/registration/courts/`
- `/api/registration/judges/`
- `/api/registration/clerks/`
- `/api/registration/lawfirms/`
- `/api/registration/lawyers/`
- `/api/registration/litigants/`

## User Guide
1. Obtain JWT token via authentication endpoint.
2. Use token in `Authorization: Bearer <token>` header for all requests.
3. Use POST to create, GET to list/retrieve, PUT/PATCH to update, DELETE to remove records.
4. For LawFirm and Lawyer registration, ensure valid registration_number/bar_number (mock LAZ API verification).

## Workflow Diagram
```mermaid
flowchart TD
    subgraph Registration
        A[User Submits Registration] --> B[JWT Auth Check]
        B --> C[Entity Validation]
        C --> D[LAZ Verification (Lawyer/LawFirm)]
        D --> E[Save to Database]
        E --> F[Return Success/Error]
    end
```

## Error Handling
- Unique constraint errors for bar_number, registration_number, national_id.
- LAZ verification failure returns 400 error for Lawyers/LawFirms.
