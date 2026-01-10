from autogen_ext.models.openai import OpenAIChatCompletionClient

from aifactory.config import ModelConfig


class ModelFactory:

    @staticmethod
    def create_client(config: ModelConfig):
        return OpenAIChatCompletionClient(
            model=config.model,
            timeout=config.timeout,
            max_retries=config.max_retries
        )