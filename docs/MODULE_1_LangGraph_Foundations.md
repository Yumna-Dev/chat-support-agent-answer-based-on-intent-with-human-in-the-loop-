# MODULE 1: LangGraph Foundations — From LCEL to State Machines

**LangChain v1.0: Production-Ready Agents Crash Course**

| Module Info | Details |
|------------|---------|
| Duration | 2-3 hours |
| Difficulty | Intermediate |
| Prerequisites | Python 3.10+, basic LLM/prompt engineering knowledge |
| Case Study | Multi-Modal Customer Support Agent (Part 1: Text-Only) |

---

## 🚀 Project Setup (uv + VS Code)

### Why `uv` for This Course

LangChain v1.0 introduces significant dependency changes. Using `uv` (created by the Astral team behind `ruff`) provides deterministic builds through lockfiles, faster dependency resolution than pip/poetry, and built-in virtual environment management. This ensures all students have identical environments regardless of their operating system.

### Step 1: Install `uv`

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Verify installation
uv --version
# Expected: uv 0.4.x or higher
```

### Step 2: Install Required VS Code Extensions

Open VS Code and install these extensions (press `Ctrl+Shift+X` or `Cmd+Shift+X`):

| Extension | ID | Purpose |
|-----------|-----|---------|
| Python | `ms-python.python` | Core Python support |
| Pylance | `ms-python.vscode-pylance` | Type checking, IntelliSense |
| Ruff | `charliermarsh.ruff` | Fast linting and formatting |
| Error Lens | `usernamehw.errorlens` | Inline error display |
| Python Environment Manager | `donjayamanne.python-environment-manager` | Easy venv switching |

You can also install via command line:

```bash
code --install-extension ms-python.python
code --install-extension ms-python.vscode-pylance
code --install-extension charliermarsh.ruff
code --install-extension usernamehw.errorlens
code --install-extension donjayamanne.python-environment-manager
```

### Step 3: Initialize the Module 1 Project

```bash
# Create and enter project directory
uv init langchain-module-1
cd langchain-module-1

# Add production dependencies
uv add langchain-core langgraph python-dotenv

# Intall your Provider (install anyone, or more if using fallback)
uv add langchain-openai
# uv add langchain-google-genai
# uv add langchain-anthropic

# Add development dependencies (can install later when start testing)
uv add --dev pytest pytest-asyncio ruff black mypy

# Verify the virtual environment was created
ls -la .venv/

# Activate the environment (for interactive use)
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate   # Windows
```

### Step 4: Configure VS Code Workspace

Create the `.vscode` directory and configuration files:

```bash
mkdir -p .vscode
```

---

## 📁 Project Structure

After setup, your Module 1 project should look like this:

```
langchain-module-1/
├── pyproject.toml           # Project dependencies and metadata
├── uv.lock                  # Lockfile (auto-generated)
├── .python-version          # Python version pinning
├── .vscode/
│   ├── settings.json        # Editor configuration
│   └── launch.json          # Debug configurations
├── .env.example             # Template for API keys
├── .env                     # Your actual API keys (gitignored)
├── .gitignore               # Git ignore patterns
├── src/
│   └── module_1/
│       ├── __init__.py
│       ├── agent.py         # Main agent implementation
│       ├── state.py         # TypedDict state definitions
│       └── config.py        # Configuration and LLM setup
└── tests/
    ├── __init__.py
    └── test_agent.py        # Unit tests
```

---

## 📄 Configuration Files

### `pyproject.toml`

```toml
[project]
name = "langchain-module-1"
version = "0.1.0"
description = "LangChain v1.0 Crash Course - Module 1: LangGraph Foundations"
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "langchain-core>=0.3.0",
    "langgraph>=0.2.0",
    "langchain-anthropic>=0.2.0",
    "python-dotenv>=1.0.0",
]

[tool.uv]
dev-dependencies = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
    "ruff>=0.4.0",
    "black>=24.0.0",
    "mypy>=1.10.0",
]

[tool.ruff]
line-length = 88
target-version = "py310"

[tool.ruff.lint]
select = ["E", "F", "I", "N", "W", "UP"]
ignore = ["E501"]

[tool.black]
line-length = 88
target-version = ["py310"]

[tool.mypy]
python_version = "3.10"
warn_return_any = true
warn_unused_ignores = true
disallow_untyped_defs = true

[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
```

### `.vscode/settings.json`

```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
    "python.terminal.activateEnvironment": true,
    "python.analysis.typeCheckingMode": "basic",
    "python.analysis.autoImportCompletions": true,

    "[python]": {
        "editor.defaultFormatter": "charliermarsh.ruff",
        "editor.formatOnSave": true,
        "editor.codeActionsOnSave": {
            "source.fixAll": "explicit",
            "source.organizeImports": "explicit"
        }
    },

    "python.testing.pytestEnabled": true,
    "python.testing.unittestEnabled": false,
    "python.testing.pytestArgs": ["tests"],

    "files.exclude": {
        "**/__pycache__": true,
        "**/.pytest_cache": true,
        "**/.mypy_cache": true,
        "**/*.egg-info": true
    },

    "editor.rulers": [88],
    "files.trimTrailingWhitespace": true,
    "files.insertFinalNewline": true
}
```

### `.vscode/launch.json`

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: Current File",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal",
            "envFile": "${workspaceFolder}/.env",
            "justMyCode": true
        },
        {
            "name": "Python: Agent Module",
            "type": "debugpy",
            "request": "launch",
            "module": "src.module_1.agent",
            "console": "integratedTerminal",
            "envFile": "${workspaceFolder}/.env"
        },
        {
            "name": "Python: Debug Tests",
            "type": "debugpy",
            "request": "launch",
            "module": "pytest",
            "args": ["-v", "tests/"],
            "console": "integratedTerminal",
            "envFile": "${workspaceFolder}/.env"
        }
    ]
}
```

### `.env.example`

```bash
# ADD LLM API Key (recommended for this course)
GEMINI_API_KEY=xxxxxxxxxxxx
# OPENAI_API_KEY=sk-xxxxxxxxxxxxx
# ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx

# LangSmith Tracing (optional but recommended) - add later
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls_xxxxxxxxxxxxx
LANGCHAIN_PROJECT=langchain-v1-module-1
```

### `.gitignore`

```gitignore
# Environment
.env
.venv/
*.env.local

# Python
__pycache__/
*.py[cod]
*$py.class
*.egg-info/
dist/
build/

# Testing
.pytest_cache/
.coverage
htmlcov/

# IDE
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# uv
uv.lock  # Optional: include if you want reproducible builds across team
```

---

## 🎯 Learning Outcomes

By the end of this module, you will be able to:

1. **Explain the architectural shift** from LCEL chains to LangGraph state machines and articulate why this matters for production systems
2. **Design TypedDict-based state schemas** that satisfy LangChain v1.0's agent requirements
3. **Build a basic StateGraph** with nodes, edges, and conditional routing
4. **Implement a text-only customer support agent** using the new declarative patterns
5. **Configure a professional development environment** using `uv` and VS Code

---

## Lecture: The Paradigm Shift — Why LangGraph?

### The Problem with LCEL Chains

LangChain Expression Language (LCEL) served the community well for simple, linear workflows. However, production systems revealed critical limitations.

**LCEL's Linear Execution Model:**

```
Input → Prompt → LLM → Parser → Output
         ↓
    (No branching)
    (No state persistence)
    (No human intervention points)
```

Consider what happens when you need to build a customer support agent that must decide whether to escalate to a human, retry a failed API call, or loop back to gather more information. LCEL's `RunnableSequence` and pipe operators (`|`) force you into awkward workarounds: nested conditionals, manual state tracking, and custom retry logic scattered throughout your codebase.

### LangGraph's State Machine Architecture

LangGraph introduces a fundamentally different mental model. Instead of thinking in terms of "chains" and "sequences," you design **state machines** with explicit nodes, edges, and transitions.

**LangGraph's Graph Execution Model:**

```
                    ┌─────────────┐
                    │   START     │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
            ┌───────│  classify   │───────┐
            │       └─────────────┘       │
            │                             │
            ▼                             ▼
     ┌─────────────┐              ┌─────────────┐
     │   respond   │              │  escalate   │
     └──────┬──────┘              └──────┬──────┘
            │                             │
            │                             │
            └───────────┬─────────────────┘
                        │
                        ▼
                    ┌─────────────┐
                    │    END      │
                    └─────────────┘
```

This architecture provides native support for branching logic (conditional edges), cycles and loops (retry mechanisms, multi-turn conversations), state persistence (checkpointing for long-running workflows), and interruption points (human-in-the-loop approval).

### The Three Core Concepts

**1. State (The Memory)**

State is a `TypedDict` that flows through every node in your graph. Unlike LCEL where each runnable receives only the output of the previous step, LangGraph nodes receive and update a shared state object.

- Note: This looks like a class, but it only tells typing tools what the dictionary should look like — Python still runs plain dicts.

```python
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[list, add_messages]  # Conversation history
    customer_id: str | None                   # Persisted context
    intent: str | None                        # Classification result
```

- explanation

```python
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages

# AgentState is NOT a real OOP class.
# It is a typing-only structure that DESCRIBES
# the expected SHAPE of a dictionary.
#
# Python will still treat values as normal dicts at runtime.
# Type checkers (MyPy, Pyright, IDEs) use this to:
# - verify allowed keys
# - verify value types
# - catch typos early
#
# No objects of AgentState are created.
# No methods exist.
# No runtime validation happens.
class AgentState(TypedDict):

    # "messages" is a dictionary key whose value must be a list.
    # Annotated[...] attaches extra metadata for frameworks (LangGraph),
    # NOT for Python runtime.
    #
    # add_messages tells LangGraph HOW to merge this field
    # when state updates occur (append instead of overwrite).
    messages: Annotated[list, add_messages]

    # customer_id is a REQUIRED key,
    # but its value may be a string OR None.
    # This is still plain dict data at runtime.
    customer_id: str | None

    # intent is a REQUIRED key,
    # but can temporarily be None until classification happens.
    intent: str | None

```

**2. Nodes (The Workers)**

Nodes are functions that receive state, perform work, and return state updates. They can call LLMs, execute tools, or perform any computation.

```python
def classify_intent(state: AgentState) -> dict:
    """Analyze the customer's message and determine intent."""
    # Node receives full state, returns partial update
    result = llm.invoke(state["messages"])
    return {"intent": result.content}
```

**3. Edges (The Control Flow)**

Edges define how state flows between nodes. Conditional edges enable branching based on state values.

```python
def route_by_intent(state: AgentState) -> str:
    """Return the name of the next node based on intent."""
    if state["intent"] == "complaint":
        return "escalate_node"
    return "respond_node"
```

### Why This Matters for Production

The state machine model directly addresses production requirements.

**Observability**: Every state transition is traceable. You can inspect exactly what state existed at each step, making debugging deterministic rather than probabilistic.

**Resilience**: Checkpointing allows you to persist state between runs. If a workflow fails halfway through, you can resume from the last checkpoint rather than starting over.

**Human-in-the-Loop**: Interrupt points let you pause execution, present state to a human for approval, and resume based on their input. This is essential for high-stakes operations like refunds or account changes.

**Testability**: Nodes are pure functions that transform state. You can unit test each node in isolation by providing mock state inputs.

---

## ⚠️ Critical v1.0 Update

**DEPRECATED PATTERNS — DO NOT USE:**

```python
# ❌ DEPRECATED: AgentExecutor
from langchain.agents import AgentExecutor, create_react_agent

# ❌ DEPRECATED: LCEL chains for agents
agent = prompt | llm | output_parser

# ❌ DEPRECATED: RunnableSequence for control flow
from langchain_core.runnables import RunnableSequence
```

**v1.0 PATTERNS — USE THESE:**

```python
# ✅ CORRECT: StateGraph for all agent construction
from langgraph.graph import StateGraph, START, END

# ✅ CORRECT: create_agent() factory (Module 2)
from langgraph.prebuilt import create_agent

# ✅ CORRECT: TypedDict state with message annotation
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
```

The `create_react_agent` and `AgentExecutor` classes remain in the codebase for backward compatibility but are no longer maintained. All new development should use `StateGraph` directly or the `create_agent()` factory method introduced in LangChain v1.0.

---

## Code Implementation

### `src/module_1/state.py` — State Definitions

```python
"""
State definitions for the Customer Support Agent.

LangChain v1.0 requires TypedDict-based state for all agents.
The `add_messages` annotation ensures message history is properly
accumulated rather than overwritten.
"""

from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages


class CustomerSupportState(TypedDict):
    """
    State schema for the text-only customer support agent.

    Attributes:
        messages: Conversation history with automatic accumulation.
                  The `add_messages` annotation appends new messages
                  rather than replacing the entire list.
        customer_id: Optional identifier for CRM lookups (Module 2).
        intent: Classified intent of the customer's request.
        sentiment: Detected emotional tone (positive/neutral/negative).
        needs_escalation: Flag indicating human handoff required.
        response_draft: Generated response before final formatting.
    """

    messages: Annotated[list, add_messages]
    customer_id: str | None
    intent: str | None
    sentiment: str | None
    needs_escalation: bool
    response_draft: str | None


def create_initial_state(customer_id: str | None = None) -> CustomerSupportState:
    """
    Factory function for creating a clean initial state.

    Args:
        customer_id: Optional customer identifier for personalization.

    Returns:
        A CustomerSupportState with all fields initialized.
    """
    return CustomerSupportState(
        messages=[],
        customer_id=customer_id,
        intent=None,
        sentiment=None,
        needs_escalation=False,
        response_draft=None,
    )
```

### `src/module_1/config.py` — LLM Configuration

```python
"""
Configuration and LLM setup for the Customer Support Agent.

This module handles environment loading and model initialization.
We use Claude Opus 4.5 as the default, with fallback instructions for OpenAI.
"""

import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic


# Load environment variables from .env file
load_dotenv()


def get_llm(
    model: str = "claude-opus-4-20250514",
    temperature: float = 0.3,
    max_tokens: int = 1024,
) -> ChatAnthropic:
    """
    Initialize the LLM with production-ready defaults.

    Args:
        model: Model identifier. Defaults to Claude Opus 4.5.
        temperature: Sampling temperature. Lower = more deterministic.
        max_tokens: Maximum response length.

    Returns:
        Configured ChatAnthropic instance.

    Raises:
        ValueError: If ANTHROPIC_API_KEY is not set.
    """
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError(
            "ANTHROPIC_API_KEY not found in environment. "
            "Please set it in your .env file."
        )

    return ChatAnthropic(
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        api_key=api_key,
    )


# System prompts for different agent nodes
SYSTEM_PROMPTS = {
    "classifier": """You are an intent classifier for a customer support system.
Analyze the customer's message and classify their intent into ONE of these categories:
- billing: Questions about charges, invoices, payment methods
- technical: Product issues, bugs, how-to questions
- account: Login problems, profile updates, subscription changes
- feedback: Compliments, complaints, suggestions
- general: Greetings, off-topic, unclear requests

Also assess sentiment as: positive, neutral, or negative.

Respond in this exact format:
INTENT: <category>
SENTIMENT: <sentiment>
ESCALATE: <yes/no>

Set ESCALATE to "yes" if the customer seems very frustrated, mentions legal action,
or requests to speak with a human.""",

    "responder": """You are a helpful customer support agent. Based on the
classified intent and sentiment, provide a warm, professional response.

Guidelines:
- Acknowledge the customer's feelings if sentiment is negative
- Be concise but thorough
- If you cannot fully resolve the issue, explain next steps
- Never make promises about refunds or policy exceptions
- End with an offer to help further""",
}
```

### `src/module_1/agent.py` — Main Agent Implementation

```python
"""
Customer Support Agent — Module 1 Implementation

This module demonstrates the core LangGraph patterns:
1. TypedDict state management
2. Node functions that transform state
3. Conditional edge routing
4. Graph compilation and execution

The agent classifies customer intent, detects sentiment,
routes to appropriate response logic, and generates helpful replies.
"""

from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langgraph.graph import StateGraph, START, END

from .state import CustomerSupportState, create_initial_state
from .config import get_llm, SYSTEM_PROMPTS


# Initialize the LLM (module-level for reuse)
llm = get_llm()


# =============================================================================
# NODE FUNCTIONS
# =============================================================================


def classify_node(state: CustomerSupportState) -> dict:
    """
    Classify the customer's intent and sentiment.

    This node analyzes the latest customer message and extracts:
    - Intent category (billing, technical, account, feedback, general)
    - Sentiment (positive, neutral, negative)
    - Escalation flag (whether human handoff is needed)

    Args:
        state: Current agent state with message history.

    Returns:
        Partial state update with intent, sentiment, and escalation flag.
    """
    # Build the classification prompt
    messages = [
        SystemMessage(content=SYSTEM_PROMPTS["classifier"]),
        *state["messages"],  # Include conversation history
    ]

    # Invoke the LLM
    response = llm.invoke(messages)

    # Parse the structured response
    content = response.content
    intent = "general"
    sentiment = "neutral"
    needs_escalation = False

    for line in content.strip().split("\n"):
        line = line.strip()
        if line.startswith("INTENT:"):
            intent = line.replace("INTENT:", "").strip().lower()
        elif line.startswith("SENTIMENT:"):
            sentiment = line.replace("SENTIMENT:", "").strip().lower()
        elif line.startswith("ESCALATE:"):
            needs_escalation = "yes" in line.lower()

    return {
        "intent": intent,
        "sentiment": sentiment,
        "needs_escalation": needs_escalation,
    }


def respond_node(state: CustomerSupportState) -> dict:
    """
    Generate a helpful response based on classified intent.

    This node creates a contextual response using:
    - The customer's original message
    - Classified intent and sentiment
    - Appropriate tone adjustments

    Args:
        state: Current agent state with classification results.

    Returns:
        Partial state update with AI response message.
    """
    # Build context-aware prompt
    context = f"""Customer Intent: {state['intent']}
Customer Sentiment: {state['sentiment']}

Please respond appropriately to the customer's message."""

    messages = [
        SystemMessage(content=SYSTEM_PROMPTS["responder"]),
        SystemMessage(content=context),
        *state["messages"],
    ]

    # Generate response
    response = llm.invoke(messages)

    # Return as a message to be added to history
    return {
        "messages": [AIMessage(content=response.content)],
        "response_draft": response.content,
    }


def escalate_node(state: CustomerSupportState) -> dict:
    """
    Handle escalation to human support.

    This node generates an acknowledgment message and flags
    the conversation for human review.

    Args:
        state: Current agent state.

    Returns:
        Partial state update with escalation message.
    """
    escalation_message = (
        "I understand this is important to you, and I want to make sure "
        "you get the best possible help. I'm connecting you with a member "
        "of our support team who can assist you further. They'll be with "
        "you shortly. Is there anything else you'd like me to note for them?"
    )

    return {
        "messages": [AIMessage(content=escalation_message)],
        "response_draft": escalation_message,
    }


# =============================================================================
# ROUTING FUNCTIONS
# =============================================================================


def route_after_classification(state: CustomerSupportState) -> str:
    """
    Determine the next node based on classification results.

    This is a conditional edge function that routes to either
    the escalation node or the response node.

    Args:
        state: Current agent state with classification results.

    Returns:
        Name of the next node: "escalate" or "respond".
    """
    if state["needs_escalation"]:
        return "escalate"
    return "respond"


# =============================================================================
# GRAPH CONSTRUCTION
# =============================================================================


def build_support_agent() -> StateGraph:
    """
    Construct the customer support agent graph.

    Graph structure:
        START → classify → (conditional) → respond → END
                              ↓
                           escalate → END

    Returns:
        Compiled StateGraph ready for execution.
    """
    # Initialize the graph with our state schema
    graph = StateGraph(CustomerSupportState)

    # Add nodes
    graph.add_node("classify", classify_node)
    graph.add_node("respond", respond_node)
    graph.add_node("escalate", escalate_node)

    # Add edges
    # START always goes to classify
    graph.add_edge(START, "classify")

    # Conditional routing after classification
    graph.add_conditional_edges(
        "classify",
        route_after_classification,
        {
            "respond": "respond",
            "escalate": "escalate",
        },
    )

    # Both respond and escalate lead to END
    graph.add_edge("respond", END)
    graph.add_edge("escalate", END)

    # Compile the graph
    return graph.compile()


# =============================================================================
# EXECUTION
# =============================================================================


def run_support_agent(customer_message: str, customer_id: str | None = None) -> dict:
    """
    Execute the support agent with a customer message.

    Args:
        customer_message: The customer's input text.
        customer_id: Optional customer identifier.

    Returns:
        Final state after agent execution.
    """
    # Build the agent
    agent = build_support_agent()

    # Create initial state with the customer's message
    initial_state = create_initial_state(customer_id)
    initial_state["messages"] = [HumanMessage(content=customer_message)]

    # Execute the graph
    final_state = agent.invoke(initial_state)

    return final_state


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================


if __name__ == "__main__":
    # Example usage
    test_messages = [
        "Hi, I have a question about my recent bill. There's a charge I don't recognize.",
        "This is ridiculous! I've been waiting for a refund for 3 weeks! I want to speak to a manager!",
        "How do I reset my password?",
        "I just wanted to say your product is amazing. Thanks!",
    ]

    print("=" * 60)
    print("CUSTOMER SUPPORT AGENT — MODULE 1 DEMO")
    print("=" * 60)

    for i, message in enumerate(test_messages, 1):
        print(f"\n--- Test Case {i} ---")
        print(f"Customer: {message}\n")

        result = run_support_agent(message)

        print(f"Intent: {result['intent']}")
        print(f"Sentiment: {result['sentiment']}")
        print(f"Escalated: {result['needs_escalation']}")
        print(f"\nAgent Response:")
        print(result["response_draft"])
        print("-" * 40)
```

### `src/module_1/__init__.py` — Package Initialization

```python
"""
Module 1: LangGraph Foundations

This module provides the core customer support agent implementation
demonstrating LangChain v1.0's StateGraph patterns.
"""

from .agent import build_support_agent, run_support_agent
from .state import CustomerSupportState, create_initial_state
from .config import get_llm

__all__ = [
    "build_support_agent",
    "run_support_agent",
    "CustomerSupportState",
    "create_initial_state",
    "get_llm",
]
```

### `tests/test_agent.py` — Unit Tests

```python
"""
Unit tests for the Customer Support Agent.

These tests validate:
1. State initialization
2. Individual node behavior
3. Graph compilation
4. End-to-end execution
"""

import pytest
from unittest.mock import Mock, patch
from langchain_core.messages import HumanMessage, AIMessage

from src.module_1.state import CustomerSupportState, create_initial_state
from src.module_1.agent import (
    classify_node,
    respond_node,
    escalate_node,
    route_after_classification,
    build_support_agent,
)


class TestStateInitialization:
    """Tests for state creation and structure."""

    def test_create_initial_state_default(self):
        """Initial state should have correct defaults."""
        state = create_initial_state()

        assert state["messages"] == []
        assert state["customer_id"] is None
        assert state["intent"] is None
        assert state["sentiment"] is None
        assert state["needs_escalation"] is False
        assert state["response_draft"] is None

    def test_create_initial_state_with_customer_id(self):
        """Initial state should accept customer_id."""
        state = create_initial_state(customer_id="CUST-12345")

        assert state["customer_id"] == "CUST-12345"


class TestRouting:
    """Tests for conditional edge routing."""

    def test_route_to_escalate_when_flagged(self):
        """Should route to escalate when needs_escalation is True."""
        state: CustomerSupportState = {
            "messages": [],
            "customer_id": None,
            "intent": "billing",
            "sentiment": "negative",
            "needs_escalation": True,
            "response_draft": None,
        }

        result = route_after_classification(state)
        assert result == "escalate"

    def test_route_to_respond_when_not_flagged(self):
        """Should route to respond when needs_escalation is False."""
        state: CustomerSupportState = {
            "messages": [],
            "customer_id": None,
            "intent": "technical",
            "sentiment": "neutral",
            "needs_escalation": False,
            "response_draft": None,
        }

        result = route_after_classification(state)
        assert result == "respond"


class TestEscalateNode:
    """Tests for the escalation node."""

    def test_escalate_returns_message(self):
        """Escalate node should return an AI message."""
        state: CustomerSupportState = {
            "messages": [HumanMessage(content="I want a manager!")],
            "customer_id": None,
            "intent": "billing",
            "sentiment": "negative",
            "needs_escalation": True,
            "response_draft": None,
        }

        result = escalate_node(state)

        assert "messages" in result
        assert len(result["messages"]) == 1
        assert isinstance(result["messages"][0], AIMessage)
        assert "support team" in result["messages"][0].content.lower()


class TestGraphCompilation:
    """Tests for graph structure."""

    def test_build_support_agent_compiles(self):
        """Graph should compile without errors."""
        agent = build_support_agent()

        # Verify it's a compiled graph
        assert agent is not None
        assert hasattr(agent, "invoke")

    def test_graph_has_expected_nodes(self):
        """Graph should contain all expected nodes."""
        from langgraph.graph import StateGraph

        graph = StateGraph(CustomerSupportState)
        graph.add_node("classify", classify_node)
        graph.add_node("respond", respond_node)
        graph.add_node("escalate", escalate_node)

        # Verify nodes were added
        assert "classify" in graph.nodes
        assert "respond" in graph.nodes
        assert "escalate" in graph.nodes


class TestClassifyNode:
    """Tests for classification with mocked LLM."""

    @patch("src.module_1.agent.llm")
    def test_classify_parses_response_correctly(self, mock_llm):
        """Classify node should parse LLM response into state fields."""
        # Mock the LLM response
        mock_response = Mock()
        mock_response.content = """INTENT: billing
SENTIMENT: negative
ESCALATE: no"""
        mock_llm.invoke.return_value = mock_response

        state: CustomerSupportState = {
            "messages": [HumanMessage(content="Why was I charged twice?")],
            "customer_id": None,
            "intent": None,
            "sentiment": None,
            "needs_escalation": False,
            "response_draft": None,
        }

        result = classify_node(state)

        assert result["intent"] == "billing"
        assert result["sentiment"] == "negative"
        assert result["needs_escalation"] is False

    @patch("src.module_1.agent.llm")
    def test_classify_detects_escalation(self, mock_llm):
        """Classify node should detect escalation requests."""
        mock_response = Mock()
        mock_response.content = """INTENT: billing
SENTIMENT: negative
ESCALATE: yes"""
        mock_llm.invoke.return_value = mock_response

        state: CustomerSupportState = {
            "messages": [HumanMessage(content="I demand a manager!")],
            "customer_id": None,
            "intent": None,
            "sentiment": None,
            "needs_escalation": False,
            "response_draft": None,
        }

        result = classify_node(state)

        assert result["needs_escalation"] is True


# =============================================================================
# Integration test (requires API key)
# =============================================================================


@pytest.mark.skipif(
    "ANTHROPIC_API_KEY" not in __import__("os").environ,
    reason="Requires ANTHROPIC_API_KEY for integration test",
)
class TestIntegration:
    """Integration tests that require a live API key."""

    def test_full_agent_execution(self):
        """Full agent should execute without errors."""
        from src.module_1.agent import run_support_agent

        result = run_support_agent("How do I change my email address?")

        assert result["intent"] is not None
        assert result["sentiment"] is not None
        assert result["response_draft"] is not None
        assert len(result["messages"]) >= 2  # Human + AI
```

### `tests/__init__.py`

```python
"""Test package for Module 1."""
```

---

## 🏋️ Hands-On Exercise

### Exercise 1: Add a New Intent Category

Your task is to extend the agent to handle a new intent category: **"cancellation"** for customers wanting to cancel their subscription.

**Steps:**

1. Update the classifier system prompt in `config.py` to include the new category
2. Add a new node function `cancellation_node` that provides specific cancellation information
3. Update the routing function to direct cancellation intents to the new node
4. Add the new node and edges to the graph

**Expected Behavior:**

```
Customer: "I want to cancel my subscription."

Agent Response:
"I understand you'd like to cancel your subscription. Before we proceed,
I want to make sure you're aware of what you'll lose access to..."
```

**Validation Commands:**

```bash
# Run the tests
uv run pytest tests/ -v

# Run the agent with your test case
uv run python -c "
from src.module_1.agent import run_support_agent
result = run_support_agent('I want to cancel my subscription')
print(f'Intent: {result[\"intent\"]}')
print(f'Response: {result[\"response_draft\"]}')
"
```

### Exercise 2: Add Response Quality Logging

Add a simple logging mechanism that records each interaction for quality review.

**Requirements:**

1. Create a new file `src/module_1/logging_utils.py`
2. Log timestamp, customer message, intent, sentiment, and response
3. Append logs to `interactions.jsonl` (JSON Lines format)

**Starter Code:**

```python
# src/module_1/logging_utils.py
import json
from datetime import datetime
from pathlib import Path

def log_interaction(
    customer_message: str,
    intent: str,
    sentiment: str,
    response: str,
    log_file: Path = Path("interactions.jsonl"),
) -> None:
    """Log an interaction to JSONL file."""
    # Your implementation here
    pass
```

---

## 📝 Quiz

Test your understanding of the concepts covered in this module.

**Question 1:** What is the primary advantage of LangGraph's state machine model over LCEL chains for production agents?

A) Faster execution speed due to compiled graphs
B) Native support for branching, cycles, and interruption points
C) Automatic GPU acceleration for LLM calls
D) Built-in rate limiting for API calls

**Question 2:** In LangChain v1.0, what is the purpose of the `add_messages` annotation in a TypedDict state?

A) It validates that messages are properly formatted
B) It ensures new messages are appended rather than replacing the list
C) It compresses message history to save memory
D) It automatically summarizes long conversations

**Question 3:** Which of the following is the CORRECT way to define a conditional edge in LangGraph?

A) `graph.add_edge("node_a", "node_b", condition=lambda x: x["flag"])`
B) `graph.add_conditional_edges("source", routing_function, {"option1": "node1", "option2": "node2"})`
C) `graph.add_branch("source", "node1", "node2", condition_fn)`
D) `graph.conditional_route("source", {"node1": condition1, "node2": condition2})`

**Question 4:** What happens when a node function in LangGraph returns a partial state dictionary (not all fields)?

A) The graph raises a ValidationError
B) Missing fields are set to None
C) Only the returned fields are updated; other fields retain their values
D) The entire state is replaced with the returned dictionary

**Question 5:** Which deprecated pattern should you AVOID when building agents in LangChain v1.0?

A) `StateGraph` with `TypedDict` state
B) `create_agent()` factory method
C) `AgentExecutor` with `create_react_agent`
D) Conditional edges for routing

---

### Quiz Answers

1. **B** — LangGraph's state machine model provides native support for branching logic, cycles (for retries and multi-turn conversations), and interruption points (for human-in-the-loop workflows). These features require awkward workarounds in LCEL's linear chain model.

2. **B** — The `add_messages` annotation is a reducer function that tells LangGraph to append new messages to the existing list rather than replacing it. This is essential for maintaining conversation history across node executions.

3. **B** — The correct syntax uses `add_conditional_edges` with three arguments: the source node name, a routing function that returns the next node name, and a dictionary mapping possible return values to target node names.

4. **C** — LangGraph uses partial updates. When a node returns `{"intent": "billing"}`, only the `intent` field is updated. All other state fields retain their previous values. This allows nodes to focus on their specific responsibilities.

5. **C** — `AgentExecutor` and `create_react_agent` are deprecated in LangChain v1.0. While they remain for backward compatibility, all new development should use `StateGraph` directly or the new `create_agent()` factory method (covered in Module 2).

---

## 🔧 Troubleshooting Guide

### Issue 1: `uv` not finding Python 3.10+

**Symptom:**
```
error: No interpreter found for Python >=3.10
```

**Cause:** `uv` cannot locate a compatible Python installation.

**Solution:**
```bash
# Option 1: Install Python via uv (recommended)
uv python install 3.11

# Option 2: Specify Python path explicitly
uv venv --python /usr/local/bin/python3.11

# Option 3: On macOS with Homebrew
brew install python@3.11
uv venv --python $(brew --prefix python@3.11)/bin/python3.11
```

### Issue 2: `ModuleNotFoundError: No module named 'src'`

**Symptom:**
```
ModuleNotFoundError: No module named 'src.module_1'
```

**Cause:** Python cannot find the `src` package because it's not installed in editable mode.

**Solution:**
```bash
# Ensure you're in the project root
cd langchain-module-1

# Install the package in editable mode
uv pip install -e .

# Alternative: Run with PYTHONPATH
PYTHONPATH=. uv run python -m src.module_1.agent
```

### Issue 3: `ANTHROPIC_API_KEY not found`

**Symptom:**
```
ValueError: ANTHROPIC_API_KEY not found in environment.
```

**Cause:** The `.env` file is missing or not being loaded.

**Solution:**
```bash
# Create .env from template
cp .env.example .env

# Edit .env and add your key
nano .env  # or use any editor

# Verify it loads
uv run python -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('ANTHROPIC_API_KEY')[:10] + '...')"
```

### Issue 4: VS Code not recognizing the virtual environment

**Symptom:** IntelliSense not working, import errors shown in editor despite code running correctly.

**Cause:** VS Code hasn't selected the correct Python interpreter.

**Solution:**
1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on macOS)
2. Type "Python: Select Interpreter"
3. Choose the `.venv` interpreter: `./venv/bin/python`
4. Reload the window if needed: `Ctrl+Shift+P` → "Developer: Reload Window"

### Issue 5: `uv.lock` conflicts after adding dependencies

**Symptom:**
```
error: Requirements are not compatible with the project's lock file
```

**Cause:** Manual edits to `pyproject.toml` without updating the lockfile.

**Solution:**
```bash
# Regenerate the lockfile
uv lock

# If that fails, remove and recreate
rm uv.lock
uv sync
```

---

## 📚 Further Reading

### Official Documentation

1. **LangGraph Conceptual Guide**: https://langchain-ai.github.io/langgraph/concepts/
2. **LangChain v1.0 Migration Guide**: https://python.langchain.com/docs/versions/migrating_chains/
3. **StateGraph API Reference**: https://langchain-ai.github.io/langgraph/reference/graphs/

### GitHub Examples

1. **LangGraph Examples Repository**: https://github.com/langchain-ai/langgraph/tree/main/examples
2. **Customer Support Bot Template**: https://github.com/langchain-ai/langgraph/tree/main/examples/customer-support

### Video Resources

1. **LangChain YouTube — Introduction to LangGraph**: Search "LangChain LangGraph introduction" on YouTube
2. **Anthropic's Claude Integration Guide**: https://docs.anthropic.com/en/docs/build-with-claude/langchain

### Related Tools

1. **LangSmith** (Observability): https://smith.langchain.com/
2. **uv Documentation**: https://docs.astral.sh/uv/

---

## Module 1 Summary

In this module, you established the foundation for building production-ready agents with LangChain v1.0. You learned why the shift from LCEL chains to LangGraph state machines matters for real-world applications. You built a complete development environment using `uv` and VS Code with proper configuration. You implemented a text-only customer support agent demonstrating TypedDict state management, node functions for processing, and conditional edge routing for branching logic.

**Key Takeaways:**

- State machines provide the control flow primitives (branching, cycles, interrupts) that production agents require
- TypedDict-based state with `add_messages` annotation is mandatory for LangChain v1.0 agents
- Nodes are pure functions that receive full state and return partial updates
- Conditional edges enable dynamic routing based on state values

**Next Module Preview:**

In Module 2, you'll replace manual graph construction with the `create_agent()` factory method and add tool calling capabilities. Your customer support agent will gain the ability to look up CRM data, create support tickets, and search a knowledge base.

---

*Course Version: 1.0.0 | Last Updated: October 2025 | LangChain v1.0 Compatible*
