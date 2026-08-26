from app.database.models import KnowledgeDocument
def search(q,db,k=5):
 terms={x.lower() for x in q.split() if len(x)>2};rows=db.query(KnowledgeDocument).all();rows=sorted(rows,key=lambda r:len(terms&set(r.content.lower().split())),reverse=True);return [r for r in rows[:k] if r.content]
