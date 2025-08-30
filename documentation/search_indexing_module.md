# JMS Search & Indexing Module Documentation

## Purpose
Enable quick retrieval of cases, users, documents, lawyers, and law firms in the Judicial Management System (JMS).

---

## Core Features
- Case search by case_id, parties, court, status, lawyer
- Document search by metadata (title, case_id, uploaded_by)
- Full-text document search using SQLite FTS5
- Lawyer search by LAZ registration number, name, firm
- Law firm search by name, address

---

## API Endpoints & Usage Examples

### Case Search
```http
GET /search/cases?q=Smith
```
Response:
{
  "cases": [ ... ]
}

### Document Search
```http
GET /search/documents?q=contract
```
Response:
{
  "documents": [ ... ]
}

### Full-Text Document Search
```http
GET /search/documents/fulltext?q=evidence
```
Response:
{
  "documents": [ ... ]
}

### Lawyer Search
```http
GET /search/lawyers?reg_no=LAZ12345
```
Response:
{
  "lawyers": [ ... ]
}

### Law Firm Search
```http
GET /search/firms?q=Legal Partners
```
Response:
{
  "firms": [ ... ]
}

---

## Integration Points
- Search endpoints can be called by any module (case management, document management, public portal, admin dashboard)
- Full-text search requires SQLite FTS5 extension and a populated `document_fts` table

---

## Best Practices
- Use indexed fields for fast lookups
- Regularly update FTS5 tables for accurate full-text search
- Validate and sanitize search queries to prevent SQL injection

---

## Contact & Support
For integration or search support, contact the JMS development team or refer to `core/search.py` for implementation details.
