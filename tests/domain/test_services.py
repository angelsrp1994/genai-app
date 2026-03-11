from src.domain.services import AgentService

service = AgentService()


def test_create_conversation():
    conversation_id, _ = service.run(message="How can you help me?")
    assert isinstance(conversation_id, str)

    _, response = service.run(message="can you tell me a joke?", conversation_id=conversation_id)
    assert isinstance(response, str)
