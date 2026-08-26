import httpx
from app.core.config import settings
def generate(prompt):
 try:
  r=httpx.post(f"{settings.llm_base_url}/api/generate",json={"model":settings.llm_model,"prompt":prompt,"stream":False},timeout=60);r.raise_for_status();return r.json().get("response","")
 except Exception:return "AI service unavailable. Please try again or contact support."
