from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.services.agent_service import execute
from app.schemas.all import ChatRequest
router=APIRouter()
@router.post("/sessions/{session_id}/messages")
def message(session_id:str,x:ChatRequest,db:Session=Depends(get_db)):
 x.session_id=session_id;return execute(x,db)
