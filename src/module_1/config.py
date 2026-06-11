"""
Configuration and LLM setup for the Customer Support Agent.

This module handles environment loading and model initialization.
You can use one LLM as the default, with fallback instructions for other.
"""

import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load environment variables from .env file
load_dotenv()

def get_llm(
    model: str = "gpt-5-nano",
    temperature: float = 0.3,
    max_tokens: int = 1024,
) -> ChatOpenAI:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY not found in environment. "
            "Please set it in your .env file."
        )

    return ChatOpenAI(
        model=model,
        temperature=temperature, # Creativity level (0-1)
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

# from langchain_google_genai import ChatGoogleGenerativeAI

# def get_llm(
#     model: str = "gemini-2.0-flash-exp",
#     temperature: float = 0.3,
#     max_tokens: int = 1024,
# ) -> ChatGoogleGenerativeAI:
#     api_key = os.getenv("GEMINI_API_KEY")
#     if not api_key:
#         raise ValueError(
#             "GEMINI_API_KEY not found in environment. "
#             "Please set it in your .env file."
#         )

#     return ChatGoogleGenerativeAI(
#         model=model,
#         temperature=temperature, # Creativity level (0-1)
#         max_tokens=max_tokens,
#         api_key=api_key,
#     )


# from langchain_anthropic import ChatAnthropic

# def get_llm(
#     model: str = "claude-opus-4-20250514",
#     temperature: float = 0.3,
#     max_tokens: int = 1024,
# ) -> ChatAnthropic:
#     """
#     Initialize the LLM with production-ready defaults.

#     Args:
#         model: Model identifier. Defaults to Claude Opus 4.5.
#         temperature: Sampling temperature. Lower = more deterministic.
#         max_tokens: Maximum response length.

#     Returns:
#         Configured ChatAnthropic instance.

#     Raises:
#         ValueError: If ANTHROPIC_API_KEY is not set.
#     """
#     api_key = os.getenv("ANTHROPIC_API_KEY")
#     if not api_key:
#         raise ValueError(
#             "ANTHROPIC_API_KEY not found in environment. "
#             "Please set it in your .env file."
#         )

#     return ChatAnthropic(
#         model=model,
#         temperature=temperature,
#         max_tokens=max_tokens,
#         api_key=api_key,
#     )
