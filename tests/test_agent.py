"""
Unit tests for the Customer Support Agent.

These tests validate:
1. State initialization
2. Individual node behavior
3. Graph compilation
4. End-to-end execution
"""

import os
from unittest.mock import Mock, patch

import pytest
from langchain_core.messages import AIMessage, HumanMessage

from src.module_1.agent import (
    build_support_agent,
    classify_node,
    escalate_node,
    respond_node,
    route_after_classification,
)
from src.module_1.state import CustomerSupportState, create_initial_state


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
    "ANTHROPIC_API_KEY" not in os.environ,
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
