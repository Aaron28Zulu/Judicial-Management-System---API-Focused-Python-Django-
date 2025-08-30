# Models Module Documentation

## Overview
Defines Django ORM models for all registration entities in the Judicial Management System. Models specify fields, relationships, and constraints for database storage.

## Entities & Fields
- **Court**: court_id, name, level, jurisdiction, location, contact_info
- **Judge**: judge_id, full_name, specialization, assigned_court (FK Courts)
- **Clerk**: clerk_id, full_name, role, assigned_court (FK Courts)
- **LawFirm**: firm_id, firm_name, registration_number, address, contact_info
- **Lawyer**: lawyer_id, full_name, bar_number, specialization, law_firm (nullable FK LawFirms)
- **Litigant**: litigant_id, name, national_id, contact_info

## Usage Guide
- Each model is defined as a Django class in `models.py`.
- ForeignKey relationships link Judges and Clerks to Courts, Lawyers to LawFirms.
- Unique constraints are enforced for bar_number, registration_number, national_id.

## Example Workflow
```mermaid
flowchart TD
    A[Create Model Instance] --> B[Validate Fields]
    B --> C[Save to Database]
    C --> D[Query/Update/Delete]
```

## Error Handling
- Unique constraint violations raise IntegrityError.
- Field validation errors are handled by DRF serializers.
