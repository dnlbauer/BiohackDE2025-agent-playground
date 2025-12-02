"""CLI entry point for the LangGraph test agent."""

import asyncio
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

from langgraph_test.callbacks import MessageLoggerCallback


async def main(message: str):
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

    # Initialize MCP client with Cordra server
    mcp_client = MultiServerMCPClient(
        {
            "cordra": {
                "transport": "stdio",
                "command": "uvx",
                "args": ["cordra-mcp@latest"],
                "env": {
                    "CORDRA_BASE_URL": os.getenv("CORDRA_BASE_URL"),
                    "LOGLEVEL": "error",
                },
            }
        }
    )

    # Load tools from Cordra MCP server
    tools = await mcp_client.get_tools()

    system_prompt = (
        "You are a helpful assistant with access to the Cordra repository at wildlive.senckenberg.de. You can search and count objects in the repository."
        " Use the provided tools to answer user queries."
        " Dont ask questions in your responses. Only answer the initial query."
    )
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt,
    )

    # Run the agent
    print("=" * 60)
    print("Starting agent execution...")
    print("=" * 60)

    result = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": message,
                }
            ]
        },
        config={"recursion_limit": 10},
    )


def cli_main():
    """Entry point wrapper for the CLI script."""
    from sys import argv

    message = " ".join(argv[1:])
    asyncio.run(main(message))


if __name__ == "__main__":
    cli_main()
