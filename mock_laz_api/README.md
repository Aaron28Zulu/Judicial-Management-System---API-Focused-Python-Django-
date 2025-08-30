# Mock LAZ API (Law Association of Zambia Verification Service)

## Overview
This Flask REST API simulates the Law Association of Zambia (LAZ) verification service for lawyers and law firms. It is designed for demo and integration testing with the Judicial Management System (JMS).

## Data Files
- `lawfirms.json`: Contains 26 law firms with registration_number, firm_name, address, contact_info.
- `lawyers.json`: Contains 30 lawyers with bar_number, full_name, specialization, law_firm_reg_number (linked to lawfirms).

## Endpoints
- `GET /api/verify/lawyer/<bar_number>/`  
  Returns lawyer record if found, else 404.
- `GET /api/verify/lawfirm/<registration_number>/`  
  Returns law firm record if found, else 404.

## Usage
1. Install Flask: `pip install Flask`
2. Run the API: `python app.py`
3. Access endpoints via browser or HTTP client (e.g., Postman, curl).

## Example Requests
- `GET http://localhost:5000/api/verify/lawyer/B001/`
- `GET http://localhost:5000/api/verify/lawfirm/LF001/`

## Workflow Diagram
```mermaid
sequenceDiagram
    participant JMS
    participant LAZ_API
    JMS->>LAZ_API: GET /api/verify/lawyer/{bar_number}/
    LAZ_API-->>JMS: Lawyer record or 404
    JMS->>LAZ_API: GET /api/verify/lawfirm/{registration_number}/
    LAZ_API-->>JMS: Law firm record or 404
```

## Notes
- No authentication required (demo only).
- Data is static and read from JSON files in project root.
