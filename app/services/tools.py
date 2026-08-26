from app.database.models import Customer,Order,SupportTicket
def customer(cid,db):
 r=db.get(Customer,cid);return None if not r else {"id":r.id,"name":r.name,"email":r.email}
def order(oid,db):
 r=db.get(Order,oid);return None if not r else {"id":r.id,"customer_id":r.customer_id,"status":r.status,"total":r.total}
def ticket(cid,subject,description,db):
 r=SupportTicket(customer_id=cid,subject=subject,description=description);db.add(r);db.commit();db.refresh(r);return {"ticket_id":r.id,"status":r.status}
