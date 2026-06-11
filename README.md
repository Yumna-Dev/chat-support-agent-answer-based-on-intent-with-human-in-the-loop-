# LangChain v1.0 Crash Course — Module 1

## LangGraph Foundations: From LCEL to State Machines

This module introduces the architectural shift from LangChain Expression Language (LCEL) chains to LangGraph state machines. A text-only customer support agent is built to demonstrate TypedDict-based state management, node functions, and conditional edge routing.

## Prerequisites

*   **Python:** 3.10 or higher.
*   **uv:** A high-speed package manager (replaces pip). [Installation Guide](docs.astral.sh).
*   **API Keys:** Access to at least one provider (OpenAI, Anthropic, or Google Gemini).

## Quick Start

```bash
# 1. Clone or download this module
cd langchain-module-1

# 2. Install uv (if not already installed)
# Windows (PowerShell):
powershell -ExecutionPolicy ByPass -c "irm astral.sh | iex"
# macOS/Linux:
curl -LsSf astral.sh | sh

# 3. Setup Project & Core Dependencies
# This creates a virtual environment (.venv) and installs base LangChain/LangGraph
uv sync

# 4. Install your selected AI Provider (Extras)
# Standard TOML 'extras' allow you to install only what you need:
uv sync --extra google     # For Gemini
# uv sync --extra openai   # For ChatGPT
# uv sync --extra anthropic # For Claude

# 5. Environment Configuration
cp .env.example .env
# Edit .env and add your specific API_KEY (e.g., GOOGLE_API_KEY=xxx)

# 6. Run the Agent Demo
# Use the CLI command registered in pyproject.toml
uv run run-agent

# Alternative: Direct module execution
uv run python -m src.module_1.agent

```

---

## Project Structure

```bash
langchain-module-1/
├── pyproject.toml           # Modern build-system & provider-specific 'extras'
├── uv.lock                  # 2025 standard: Precise dependency versions
├── .env.example             # Environment template
├── src/
│   └── module_1/
│       ├── agent.py          # Entry point: Graph compilation & execution
│       ├── state.py          # State definitions (TypedDict + add_messages)
│       └── config.py         # Provider logic (OpenAI/Google/Anthropic)
└── tests/
    └── test_agent.py         # Unit tests (run with 'uv run pytest')
```
---

## What You'll Learn

This module covers the core paradigm shift from imperative LCEL chains to declarative LangGraph state machines. State machines are essential for production agents through three core concepts:

*   **State:** A `TypedDict` that flows through every node. Use the `add_messages` annotation to ensure conversation history accumulates (appends) rather than being overwritten.
*   **Nodes:** Python functions that receive the current state, perform logic (like calling an LLM), and return partial updates to the state.
*   **Edges:** Define the control flow. Implement **Conditional Edges** to dynamically route the agent based on sentiment, intent, or escalation needs.

## Development & Quality Tools

The project is pre-configured with modern 2025 tooling via `pyproject.toml` to ensure code quality:

*   **Formatter (Black):** `uv run black .` — Keeps code style consistent.
*   **Linter (Ruff):** `uv run ruff check .` — Catches bugs and optimizes imports.
*   **Type Checker (Mypy):** `uv run mypy .` — Validates Type Hints for LangChain objects.
*   **Testing (Pytest):** `uv run pytest tests/ -v` — Runs automated logic tests.

## Running the Demo

The agent demo processes several test messages demonstrating different intents and escalation scenarios. When you run `uv run run-agent`, the graph will:

1.  **Classify Intent:** Determine if the user is asking about billing, tech support, or general feedback.
2.  **Detect Sentiment:** Check for frustration or positive signals.
3.  **Route Dynamically:** Use conditional edges to either answer directly or escalate to a "human" node.

## Troubleshooting

*   **"Command 'run-agent' not found":** This happens if the project isn't "installed" in the virtual environment. Ensure `tool.uv.package = true` is in your `pyproject.toml` and run `uv sync`.
*   **ModuleNotFoundError:** If you see errors for `langchain_openai` or similar, ensure you ran the specific `uv sync --extra <provider>` command.
*   **Authentication Errors:** Verify your `.env` file matches the key names expected in `config.py` (e.g., `OPENAI_API_KEY`, `GOOGLE_API_KEY`, etc.).

## Next Steps

After completing this module, proceed to **Module 2** where you will:

*   Replace manual graph construction with the `create_agent()` factory method.
*   Add **Tool Calling** capabilities (CRM lookup, ticket creation, and knowledge base search).
*   Implement persistent checkpointers for long-term memory.

## Resources

*   [LangGraph Documentation](langchain-ai.github.io)
*   [UV Build System Guide](docs.astral.sh)
*   Refer to the full course documentation in `MODULE_1_LangGraph_Foundations.md` for detailed explanations and quizzes.
