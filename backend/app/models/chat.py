from pydantic import BaseModel, Field
from typing import List, Literal, Optional
from datetime import datetime

class Message(BaseModel):
    message_id: str
    role: Literal["user", "assistant"]
    content: str
    provider: Optional[str] = None 
    model: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class ChatSession(BaseModel):
    session_id: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    messages: List[Message] = []