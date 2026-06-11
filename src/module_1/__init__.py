"""
Module 1: LangGraph Foundations

This module provides the core customer support agent implementation
demonstrating LangChain v1.0's StateGraph patterns.
"""

from .agent import build_support_agent, run_support_agent
from .config import get_llm
from .state import CustomerSupportState, create_initial_state

__all__ = [
    "build_support_agent",
    "run_support_agent",
    "CustomerSupportState",
    "create_initial_state",
    "get_llm",
]
