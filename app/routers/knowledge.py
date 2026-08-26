from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.database.models import KnowledgeDocument
from app.schemas.all import KnowledgeCreate
router=APIRouter()
@router.post("")
def create(x:KnowledgeCreate,db:Session=Depends(get_db)):
 r=KnowledgeDocument(**x.model_dump());db.add(r);db.commit();db.refresh(r);return r
@router.get("")
def list_all(db:Session=Depends(get_db)):return db.query(KnowledgeDocument).order_by(KnowledgeDocument.id.desc()).all()
