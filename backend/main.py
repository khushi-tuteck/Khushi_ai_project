
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional
from backend.database import query_chroma
from backend.utils import generate_response, detect_sensitive_data

app = FastAPI(title="Explainable Responsible AI Engine")

class AskRequest(BaseModel):
    query: str

class AskResponse(BaseModel):
    response: Optional[str] = None
    warning: Optional[str] = None
    error: Optional[str] = None

@app.post("/ask", response_model=AskResponse)
async def ask_query(request: Request):
    try:
        data = await request.json()
        query = (data.get("query") or "").strip()
        print(f"🟢 Query received: {query}")

        if not query:
            return JSONResponse(status_code=400, content={"error": "Query cannot be empty"})

        if detect_sensitive_data(query):
            print("⚠️ Sensitive data detected.")
            return JSONResponse(
                status_code=200,
                content={"warning": "Sensitive data detected! Please confirm authorization."}
            )

        context = query_chroma(query)
        print(f"🟡 Context retrieved: {str(context)[:300]}")

        ai_resp = generate_response(context, query)
        ai_resp = ai_resp or ""

        if not isinstance(ai_resp, str):
            ai_resp = str(ai_resp)

        print(f"🟢 Response generated: {ai_resp[:300]}")

        if not ai_resp.strip():
            return JSONResponse(
                status_code=200,
                content={"response": "No AI response generated. Please check OpenRouter API key or model setup."}
            )

        return JSONResponse(status_code=200, content={"response": ai_resp})

    except Exception as e:
        print(f"🔴 Backend Error: {e}")
        return JSONResponse(status_code=500, content={"error": str(e)})
