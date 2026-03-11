from src.domain.models import Message
from src.domain.repository import MessagesRepository

repository = MessagesRepository()


def test_create_conversation():
    conversation_id, _ = repository.add_messages(message=Message(role="user", content="How can you help me?"))

    repository.add_messages(
        message=Message(role="user", content="can you tell me a joke?"),
        conversation_id=conversation_id,
    )
