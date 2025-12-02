# LangGraph Test Agent

Testing out langgraph for AI agents

## Setup

1. Install dependencies with uv:
```bash
uv sync
```

2. Create a `.env` file with your OpenRouter credentials:
```bash
OPENROUTER_KEY=your_api_key_here
OPENROUTER_MODEL=your_model_name
```

## Running the Agent

Run the agent using:
```bash
uv run agent "Your query here"
```

## Project Structure

```
langgraph-test/
├── src/
│   └── langgraph_test/
│       ├── callbacks.py      # Custom callback handlers
│       └── agent.py          # CLI entry point
├── pyproject.toml
└── README.md
```
