from app.database.models import ChatMessage,AgentRun
from app.services.retrieval import search
from app.services.llm_service import generate
from app.services.tools import customer
def classify(m):
 x=m.lower()
 if any(t in x for t in ["refund","money back"]):return "REFUND",.86
 if any(t in x for t in ["order","delivery","shipping","where is"]):return "ORDER_STATUS",.90
 if any(t in x for t in ["error","not working","broken","issue"]):return "TECHNICAL_TROUBLESHOOTING",.82
 if any(t in x for t in ["cancel","cancellation"]):return "CANCELLATION",.84
 return "PRODUCT_QUESTION",.62
def execute(x,db):
 intent,confidence=classify(x.message);docs=search(x.message,db);cust=customer(x.customer_id,db);ctx="\n".join(f"[knowledge:{d.id}] {d.title}: {d.content}" for d in docs)
 prompt=f"You are a support agent. Customer:{cust}. Intent:{intent}. Use only approved knowledge. If evidence is missing, say so.\nKnowledge:{ctx}\nQuestion:{x.message}"
 answer=generate(prompt);esc=confidence<.60 or (intent=="REFUND" and "exception" in x.message.lower())
 db.add(ChatMessage(session_id=x.session_id,customer_id=x.customer_id,role="user",content=x.message));db.add(ChatMessage(session_id=x.session_id,customer_id=x.customer_id,role="assistant",content=answer));db.add(AgentRun(session_id=x.session_id,intent=intent,confidence=confidence,tools_json=[{"tool":"get_customer_profile","status":"success"}],escalated=esc));db.commit()
 if esc:answer+="\n\nThis case should be reviewed by a human support agent."
 return {"answer":answer,"intent":intent,"confidence":confidence,"escalated":esc,"citations":[{"knowledge_id":d.id,"title":d.title} for d in docs],"actions":[{"tool":"get_customer_profile","status":"success"}]}
