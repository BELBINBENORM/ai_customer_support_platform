from fastapi import APIRouter,Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.database.session import get_db
router=APIRouter()
@router.get("")
def health(db:Session=Depends(get_db)):
 try:db.execute(text("select 1"));return {"status":"ok","database":"connected"}
 except Exception:return {"status":"degraded","database":"unavailable"}
