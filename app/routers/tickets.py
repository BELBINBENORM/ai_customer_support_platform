from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.database.models import SupportTicket
from app.schemas.all import TicketCreate
router=APIRouter()
@router.post("")
def create(x:TicketCreate,db:Session=Depends(get_db)):
 r=SupportTicket(**x.model_dump());db.add(r);db.commit();db.refresh(r);return r
@router.get("/{ticket_id}")
def get(ticket_id:int,db:Session=Depends(get_db)):return db.get(SupportTicket,ticket_id)
