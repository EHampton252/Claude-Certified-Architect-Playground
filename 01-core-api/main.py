"""
Domain: Core API & SDK
Practice areas:
  - Basic messages API (single-turn and multi-turn)
  - Streaming responses
  - Model selection (Opus / Sonnet / Haiku)
  - Token counting and usage metadata
  - Vision / image inputs
  - System prompts
"""

import os
from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def basic_message() -> None:
    # TODO: send a single-turn message and print the response text
    pass


def multi_turn_conversation() -> None:
    # TODO: build a messages list and maintain conversation history across turns
    pass


def streaming_response() -> None:
    # TODO: use client.messages.stream() and print chunks as they arrive
    pass


def count_tokens() -> None:
    # TODO: use client.messages.count_tokens() before sending a request
    pass


if __name__ == "__main__":
    basic_message()
