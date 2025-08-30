from fastapi import FastAPI, HTTPException, Request
import time

app = FastAPI(title="JMS API Gateway & Integration Layer")

API_KEYS = {"demo-key": True}
RATE_LIMIT = {}

# --- Rate Limiting & API Key Management ---
def check_api_key(request: Request):
    api_key = request.headers.get("x-api-key")
    if not api_key or api_key not in API_KEYS:
        raise HTTPException(status_code=401, detail="Invalid API key")
    # Simple rate limit: 10 requests/minute
    now = int(time.time()) // 60
    key = f"{api_key}:{now}"
    RATE_LIMIT[key] = RATE_LIMIT.get(key, 0) + 1
    if RATE_LIMIT[key] > 10:
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

# --- LAZ API Mock Integration ---
@app.get("/integrations/laz/verify-lawyer/{reg_no}")
def verify_lawyer(reg_no: str, request: Request):
    check_api_key(request)
    # Mock response
    if reg_no.startswith("LAZ"):
        return {"reg_no": reg_no, "valid": True, "name": "John Zulu", "firm": "Legal Partners"}
    return {"reg_no": reg_no, "valid": False}

@app.get("/integrations/laz/verify-firm/{reg_no}")
def verify_firm(reg_no: str, request: Request):
    check_api_key(request)
    # Mock response
    if reg_no.startswith("FIRM"):
        return {"reg_no": reg_no, "valid": True, "name": "Legal Partners"}
    return {"reg_no": reg_no, "valid": False}

# --- Ministry of Justice API Mock Integration ---
@app.post("/integrations/moj/case-status")
def moj_case_status(data: dict, request: Request):
    check_api_key(request)
    # Mock response
    case_id = data.get("case_id")
    return {"case_id": case_id, "status": "Pending", "last_update": "2025-08-30"}
