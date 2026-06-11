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

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langgraph.graph import END, START, StateGraph

from .config import SYSTEM_PROMPTS, get_llm
from .state import CustomerSupportState, create_initial_state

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

def main():
    """Main entry point for running the agent demo."""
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


if __name__ == "__main__":
    main()
