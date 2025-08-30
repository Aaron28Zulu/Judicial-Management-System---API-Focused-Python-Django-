# Serializers Module Documentation

## Overview
This module defines Django REST Framework serializers for all registration entities in the Judicial Management System. Serializers handle validation, transformation, and representation of model data for API endpoints.

## Entities & Serializers
- **CourtSerializer**: Handles Court model fields and validation.
- **JudgeSerializer**: Handles Judge model fields and validation.
- **ClerkSerializer**: Handles Clerk model fields and validation.
- **LawFirmSerializer**: Handles LawFirm model fields and validation.
- **LawyerSerializer**: Handles Lawyer model fields and validation.
- **LitigantSerializer**: Handles Litigant model fields and validation.

## Usage Guide
- Import the required serializer in your views or API logic.
- Use serializer for input validation and output formatting in DRF ViewSets.
- All fields are included by default (`fields = '__all__'`).

## Example Workflow
```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Serializer
    Client->>API: POST /api/registration/lawyers/
    API->>Serializer: Validate & transform data
    Serializer-->>API: Validated data or errors
    API-->>Client: Success/Error response
```

## Error Handling
- Validation errors are returned as standard DRF error responses.
- Unique constraints (e.g., bar_number, registration_number, national_id) are enforced at the model level.
