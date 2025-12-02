import os
from dotenv import load_dotenv
from langchain.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_core.callbacks import BaseCallbackHandler
from typing import Any

# Load environment variables from .env
load_dotenv()


# Custom callback handler to log all messages
class MessageLoggerCallback(BaseCallbackHandler):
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


# Configure LLM to use OpenRouter with custom logging callback
llm = ChatOpenAI(
    model=os.getenv("OPENROUTER_MODEL"),
    api_key=os.getenv("OPENROUTER_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.5,
    callbacks=[MessageLoggerCallback()],
)


def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"


agent = create_agent(
    model=llm,
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)

# Run the agent
print("=" * 60)
print("Starting agent execution...")
print("=" * 60)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "what is the weather in sf"}]},
    config={"recursion_limit": 10},
)
