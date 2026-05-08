"""
Domain: Prompt Engineering
Practice areas:
  - Role prompting and persona assignment
  - Chain-of-thought and extended thinking
  - Few-shot examples
  - Output formatting (JSON, XML, structured data)
  - Prompt chaining (output of one call feeds the next)
  - Reducing hallucinations with grounding instructions
"""

import os
from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def role_prompting() -> None:
    # TODO: craft a system prompt that assigns a specific role/persona
    pass


def chain_of_thought() -> None:
    # TODO: instruct the model to reason step-by-step before answering
    pass


def extended_thinking() -> None:
    # TODO: enable extended thinking via the thinking parameter (claude-sonnet-4-5+)
    pass


def few_shot_examples() -> None:
    # TODO: include example input/output pairs in the prompt
    pass


def structured_output() -> None:
    # TODO: instruct the model to respond in valid JSON and parse the result
    pass


def prompt_chaining() -> None:
    # TODO: call the API twice; use the first response as context for the second
    pass


if __name__ == "__main__":
    role_prompting()
