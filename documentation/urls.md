# URLs Module Documentation

## Overview
Defines API routing for all registration endpoints using Django REST Framework routers. Ensures modular, maintainable, and discoverable API structure.

## Endpoints
- `/api/registration/courts/`
- `/api/registration/judges/`
- `/api/registration/clerks/`
- `/api/registration/lawfirms/`
- `/api/registration/lawyers/`
- `/api/registration/litigants/`

## Usage Guide
- All endpoints are registered via DRF DefaultRouter in `urls.py`.
- Include router URLs in your main Django project URLs.
- All endpoints require JWT authentication.

## Example Workflow
```mermaid
flowchart TD
    A[Client Request] --> B[DRF Router]
    B --> C[ViewSet Dispatch]
    C --> D[Response to Client]
```

## Error Handling
- 404 for invalid endpoints.
- 401/403 for unauthorized access.
- Standard DRF error responses for validation issues.
