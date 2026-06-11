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
