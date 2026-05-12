from pydantic import BaseModel, Field
from datetime import datetime
from uuid import UUID, uuid4


class IncomingMessage(BaseModel):
    source: str
    guest_name: str
    message: str
    timestamp: datetime
    booking_ref: str
    property_id: str


class NormalizedMessage(BaseModel):
    message_id: UUID = Field(default_factory=uuid4)
    source: str
    guest_name: str
    message_text: str
    timestamp: datetime
    booking_ref: str
    property_id: str
    query_type: str


class MessageResponse(BaseModel):
    message_id: UUID
    query_type: str
    drafted_reply: str
    confidence_score: float
    action: str