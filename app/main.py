from anthropic.types.beta import beta_managed_agents_multiagent_roster_entry_params
from fastapi import FastAPI
from app.models import IncomingMessage, MessageResponse
from app.classifier import classify_message
from app.utils import normalize_message
from app.claude_service import generate_reply
from app.confidence import get_confidence, get_action

app = FastAPI(
    title="Nistula Technical Assessment API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "API running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/webhook/message", response_model=MessageResponse)
def webhook(payload: IncomingMessage):

    query_type = classify_message(payload.message)

    normalized = normalize_message(payload, query_type)

    reply = generate_reply(payload.message, payload.guest_name)

    confidence = get_confidence(query_type)

    action = get_action(confidence, query_type)

    return MessageResponse(
        message_id=normalized.message_id,
        query_type=query_type,
        drafted_reply=reply,
        confidence_score=confidence,
        action=action
    )