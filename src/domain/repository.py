import uuid
from abc import ABC, abstractmethod
from typing import Any, cast

from aws_lambda_powertools import Logger
from openai import OpenAI

from src.core import settings
from src.domain.models import Message

logger = Logger(__name__)


class LLMModelInterface(ABC):
    def __init__(self):
        self.max_tokens = settings.max_tokens

    @abstractmethod
    def run(self, messages: list[dict[str, str]]) -> str:
        """Run the LLM with the given prompt and messages."""


class RemoteModelInterface(LLMModelInterface):
    def __init__(self):
        self.openai_api_key = settings.llm_api_key
        self.openai_api_base = settings.llm_endpoint
        self.model = OpenAI(api_key=settings.llm_api_key, base_url=settings.llm_endpoint)
        self.checkpoint = "HuggingFaceTB/SmolLM2-135M-Instruct"
        self.max_tokens = settings.max_tokens

    def run(self, messages: list[dict[str, str]]) -> str:
        logger.info("Running remote model with messages:", messages=messages)

        assistant_response = (
            self.model.chat.completions.create(
                model=self.checkpoint,
                messages=cast("Any", messages),
                max_tokens=self.max_tokens,
            )
            .choices[0]
            .message.content
        )

        if assistant_response is None:
            logger.error("Received empty response from the model.")
            return ""

        return assistant_response


class LocalModelInterface(LLMModelInterface):
    def __init__(self):
        from src.domain.llm import model, tokenizer

        self.model = model
        self.tokenizer = tokenizer

    def run(self, messages: list[dict[str, str]]) -> str:
        input_text = self.tokenizer.apply_chat_template(messages, tokenize=False)
        inputs = self.tokenizer.encode(input_text, return_tensors="pt").to("cpu")
        outputs = self.model.generate(**inputs, max_new_tokens=2000)
        new_tokens = outputs[0][inputs["input_ids"].shape[-1] :]

        return self.tokenizer.decode(new_tokens, skip_special_tokens=True)


class MessagesRepository:
    def __init__(self):
        self.messages = {}

    def add_messages(
        self,
        message: Message,
        conversation_id: str | None = None,
    ) -> tuple[str, list[dict[str, str]]]:
        if not conversation_id:
            conversation_id = uuid.uuid4().hex
            self.messages[conversation_id] = []

        self.messages[conversation_id].append(message)
        return conversation_id, self.get_messages(conversation_id=conversation_id)

    def get_messages(self, conversation_id: str | None = None) -> list[dict[str, str]]:
        messages = self.messages.get(conversation_id, [])
        return [message.model_dump() for message in messages]
