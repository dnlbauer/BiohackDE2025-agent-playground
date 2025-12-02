"""CLI entry point for the LangGraph test agent."""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

from langgraph_test.callbacks import MessageLoggerCallback


def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"


def main():
    """Run the agent."""
    # Load environment variables from .env
    load_dotenv()

    # Configure LLM to use OpenRouter with custom logging callback
    llm = ChatOpenAI(
        model=os.getenv("OPENROUTER_MODEL"),
        api_key=os.getenv("OPENROUTER_KEY"),
        base_url="https://openrouter.ai/api/v1",
        temperature=0.5,
        callbacks=[MessageLoggerCallback()],
    )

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


if __name__ == "__main__":
    main()
