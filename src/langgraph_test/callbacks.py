"""Custom callback handlers for logging agent interactions."""

from typing import Any
from langchain_core.callbacks import BaseCallbackHandler


class MessageLoggerCallback(BaseCallbackHandler):
    """Custom callback handler to log all messages."""

    def on_chat_model_start(
        self, serialized: dict, messages: list, **kwargs: Any
    ) -> None:
        print("\n[LLM CALL]")
        for msg in messages[0]:
            msg_type = type(msg).__name__
            print(f"  {msg_type}: {msg.content}")

    def on_llm_end(self, response, **kwargs: Any) -> None:
        print("\n[LLM RESPONSE]")
        for generation in response.generations[0]:
            message = generation.message
            print(f"  AIMessage: {message.content}")

            # Log tool calls if present
            if hasattr(message, "tool_calls") and message.tool_calls:
                print(f"  Tool Calls:")
                for tool_call in message.tool_calls:
                    print(f"    - {tool_call['name']}({tool_call['args']})")
