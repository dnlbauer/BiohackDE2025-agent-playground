# LangGraph Test Agent

Testing out langgraph for AI agents with MCP server integration.

## Setup

1. Install dependencies with uv:
```bash
uv sync
```

2. Create a `.env` file with your OpenRouter credentials:
```bash
OPENROUTER_KEY=your_api_key_here
OPENROUTER_MODEL=your_model_name

# Cordra MCP server URL
CORDRA_BASE_URL=https://wildlive.senckenberg.de/cordra
```

## Running the Agent

Run the agent using:
```bash
uv run agent "Your query here"
```

## Example:

```bash
> uv run agent "how many projects are in the cordra that reference Bolivia in their name"
============================================================
Starting agent execution...
============================================================

[LLM CALL]
  SystemMessage: You are a helpful assistant with access to the Cordra repository at wildlive.senckenberg.de. You can search and count objects in the repository. Use the provided tools to answer user queries. Dont ask questions in your responses. Only answer the initial query.
  HumanMessage: how many projects are in the cordra that reference Bolivia in their name

[LLM RESPONSE]
  AIMessage: I'll help you find out how many projects reference Bolivia in their name. I'll use the count_objects function with a query that searches for "Bolivia" in the project names.
  Tool Calls:
    - count_objects({'query': 'type:Project AND /name:Bolivia'})

[LLM CALL]
  SystemMessage: You are a helpful assistant with access to the Cordra repository at wildlive.senckenberg.de. You can search and count objects in the repository. Use the provided tools to answer user queries. Dont ask questions in your responses. Only answer the initial query.
  HumanMessage: how many projects are in the cordra that reference Bolivia in their name
  AIMessage: I'll help you find out how many projects reference Bolivia in their name. I'll use the count_objects function with a query that searches for "Bolivia" in the project names.
  ToolMessage: 1

[LLM RESPONSE]
  AIMessage: There is 1 project in the Cordra repository that references Bolivia in its name.
```
