"""
Domain: Tool Use (Function Calling)
Practice areas:
  - Defining tools with JSON schema
  - Handling tool_use content blocks in responses
  - Returning tool results and continuing the conversation
  - Parallel tool calls
  - Forcing a specific tool with tool_choice
"""

import os
import json
from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

# Example tool definitions — replace or extend these
TOOLS: list[anthropic.types.ToolParam] = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a given location.",
        "input_schema": {
            "type": "object",
            "properties": {
                "location": {"type": "string", "description": "City and country, e.g. 'London, UK'"},
            },
            "required": ["location"],
        },
    },
]


def handle_tool_call(tool_name: str, tool_input: dict) -> str:
    # TODO: implement actual tool logic and return a string result
    if tool_name == "get_weather":
        return json.dumps({"temperature": "72°F", "condition": "sunny"})
    return "unknown tool"


def single_tool_loop() -> None:
    # TODO: send a message with tools, detect tool_use stop reason,
    #       call handle_tool_call, append a tool_result message, and continue
    pass


def parallel_tool_calls() -> None:
    # TODO: define multiple tools and handle a response that invokes several at once
    pass


def forced_tool_choice() -> None:
    # TODO: use tool_choice={"type": "tool", "name": "..."} to force a specific tool
    pass


if __name__ == "__main__":
    single_tool_loop()
