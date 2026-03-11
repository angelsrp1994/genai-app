from aws_lambda_powertools import Logger

from src.core import settings
from src.domain.models import Message
from src.domain.repository import LocalModelInterface, MessagesRepository, RemoteModelInterface

logger = Logger(__name__)


class AgentService:
    def __init__(self) -> None:
        self.llm_mode = settings.llm_mode
        self.messages = MessagesRepository()

        if self.llm_mode == "local":
            self.model = LocalModelInterface()
        else:
            self.model = RemoteModelInterface()

    def run(self, message: str, conversation_id: str | None = None) -> tuple[str, str]:
        """Run the LLM with the given prompt and messages."""

        conversation_id, messages = self.messages.add_messages(
            message=Message(role="user", content=message),
            conversation_id=conversation_id,
        )

        assitant = self.model.run(messages=messages)

        conversation_id, messages = self.messages.add_messages(
            message=Message(role="assistant", content=assitant),
            conversation_id=conversation_id,
        )

        assistant_message = messages[-1].get("content", "")
        logger.info("LLM interaction completed", user_message=message, assistant_message=assistant_message)
        return conversation_id, assistant_message
