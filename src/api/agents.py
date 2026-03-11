from fastapi import APIRouter
from pydantic import BaseModel

from src.domain.services import AgentService

router = APIRouter(prefix="/api", tags=["api"])
agent = AgentService()


class ConversationRequest(BaseModel):
    conversation_id: str | None = None
    message: str


@router.post("/conversations")
async def create_conversations(request: ConversationRequest):
    response = agent.run(message=request.message, conversation_id=request.conversation_id)
    return {"conversation_id": response[0], "response": response[1]}
