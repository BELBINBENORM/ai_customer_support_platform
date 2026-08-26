from pydantic import BaseModel,Field
class KnowledgeCreate(BaseModel):title:str;content:str
class TicketCreate(BaseModel):customer_id:int;subject:str;description:str;priority:str="normal"
class ChatRequest(BaseModel):session_id:str;customer_id:int;message:str=Field(min_length=2)
class AgentRequest(ChatRequest):pass
