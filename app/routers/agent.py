from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.services.agent_service import execute
from app.schemas.all import AgentRequest
router=APIRouter()
@router.post("/execute")
def run(x:AgentRequest,db:Session=Depends(get_db)):return execute(x,db)
