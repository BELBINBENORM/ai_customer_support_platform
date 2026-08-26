from datetime import datetime
from sqlalchemy import String,Text,Integer,DateTime,ForeignKey,Float,JSON
from sqlalchemy.orm import Mapped,mapped_column
from app.database.session import Base
class KnowledgeDocument(Base):
 __tablename__="knowledge_documents";id:Mapped[int]=mapped_column(primary_key=True);title:Mapped[str]=mapped_column(String(255));content:Mapped[str]=mapped_column(Text);created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
class Customer(Base):
 __tablename__="customers";id:Mapped[int]=mapped_column(primary_key=True);name:Mapped[str]=mapped_column(String(120));email:Mapped[str]=mapped_column(String(255))
class Order(Base):
 __tablename__="orders";id:Mapped[int]=mapped_column(primary_key=True);customer_id:Mapped[int]=mapped_column(ForeignKey("customers.id"));status:Mapped[str]=mapped_column(String(40));total:Mapped[float]=mapped_column(Float)
class SupportTicket(Base):
 __tablename__="support_tickets";id:Mapped[int]=mapped_column(primary_key=True);customer_id:Mapped[int]=mapped_column(ForeignKey("customers.id"));subject:Mapped[str]=mapped_column(String(255));description:Mapped[str]=mapped_column(Text);status:Mapped[str]=mapped_column(String(40),default="open");priority:Mapped[str]=mapped_column(String(20),default="normal")
class ChatMessage(Base):
 __tablename__="chat_messages";id:Mapped[int]=mapped_column(primary_key=True);session_id:Mapped[str]=mapped_column(String(100));customer_id:Mapped[int]=mapped_column(Integer);role:Mapped[str]=mapped_column(String(20));content:Mapped[str]=mapped_column(Text)
class AgentRun(Base):
 __tablename__="agent_runs";id:Mapped[int]=mapped_column(primary_key=True);session_id:Mapped[str]=mapped_column(String(100));intent:Mapped[str]=mapped_column(String(60));confidence:Mapped[float]=mapped_column(Float);tools_json:Mapped[list]=mapped_column(JSON,default=list);escalated:Mapped[bool]=mapped_column(default=False);created_at:Mapped[datetime]=mapped_column(DateTime,default=datetime.utcnow)
