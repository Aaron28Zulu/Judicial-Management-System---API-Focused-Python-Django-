# JMS API Gateway & Integration Layer Documentation

## Purpose
Provide a clean abstraction for internal and external integrations in the Judicial Management System (JMS).

---

## Core Features
- Single entrypoint for all external calls
- Routes internal calls to correct module
- Mock integrations for demo: LAZ API, Ministry of Justice API
- Rate limiting and API key management

---

## API Endpoints & Usage Examples

### LAZ API Integration
```http
GET /integrations/laz/verify-lawyer/LAZ12345
Headers: x-api-key: demo-key
```
Response:
{
  "reg_no": "LAZ12345",
  "valid": true,
  "name": "John Zulu",
  "firm": "Legal Partners"
}

```http
GET /integrations/laz/verify-firm/FIRM67890
Headers: x-api-key: demo-key
```
Response:
{
  "reg_no": "FIRM67890",
  "valid": true,
  "name": "Legal Partners"
}

### Ministry of Justice API Integration
```http
POST /integrations/moj/case-status
Headers: x-api-key: demo-key
{
  "case_id": "JMS-2025-001"
}
```
Response:
{
  "case_id": "JMS-2025-001",
  "status": "Pending",
  "last_update": "2025-08-30"
}

---

## Rate Limiting & API Key Management
- All endpoints require `x-api-key` header
- Limit: 10 requests per minute per API key
- Returns 429 error if rate limit exceeded

---

## Integration Points
- External systems (LAZ, Ministry of Justice) interact via gateway endpoints
- Internal modules route calls through integration layer for abstraction

---

## Best Practices
- Use API keys for all external integrations
- Monitor rate limits to prevent abuse
- Update mock integrations with real APIs as available

---

## Contact & Support
For integration support, contact the JMS development team or refer to `core/integration.py` for implementation details.
