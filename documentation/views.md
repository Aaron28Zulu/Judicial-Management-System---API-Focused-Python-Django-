# Views Module Documentation

## Overview
Implements Django REST Framework ViewSets for all registration entities. Handles CRUD operations, authentication, and external verification for LawFirms and Lawyers.

## Entities & ViewSets
- **CourtViewSet**: CRUD for Court entities.
- **JudgeViewSet**: CRUD for Judge entities.
- **ClerkViewSet**: CRUD for Clerk entities.
- **LawFirmViewSet**: CRUD for LawFirm entities, includes LAZ verification.
- **LawyerViewSet**: CRUD for Lawyer entities, includes LAZ verification.
- **LitigantViewSet**: CRUD for Litigant entities.

## Usage Guide
- All endpoints require JWT authentication.
- Use DRF routers for automatic URL routing.
- LawFirm and Lawyer creation calls mock LAZ API for verification before saving.

## Example Workflow
```mermaid
sequenceDiagram
    participant Client
    participant API
    participant ViewSet
    participant LAZ_API
    Client->>API: POST /api/registration/lawyers/
    API->>ViewSet: Validate & process request
    ViewSet->>LAZ_API: Verify bar_number
    LAZ_API-->>ViewSet: Verification result
    ViewSet-->>API: Save or reject
    API-->>Client: Success/Error response
```

## Error Handling
- LAZ verification failure returns 400 error.
- Authentication errors return 401/403 responses.
- Validation errors handled by serializers.
