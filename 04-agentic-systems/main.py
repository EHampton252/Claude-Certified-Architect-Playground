"""
Domain: Agentic Systems & Multi-Agent Workflows
Practice areas:
  - Autonomous agent loop (plan → act → observe → repeat)
  - Orchestrator / subagent pattern
  - Passing context between agents
  - Injection-safe tool result handling
  - Interruption and human-in-the-loop checkpoints
  - Agent memory (in-context vs. external)
"""

import os
from dotenv import load_dotenv
import anthropic

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def run_agent_loop(task: str, max_iterations: int = 10) -> str:
    """
    Autonomous agent that runs until it produces a final_answer tool call
    or hits max_iterations.
    """
    messages: list[anthropic.types.MessageParam] = [{"role": "user", "content": task}]
    tools = []  # TODO: define tools the agent can use (search, code_exec, etc.)

    for _ in range(max_iterations):
        response = client.messages.create(
            model="claude-opus-4-7-20251001",
            max_tokens=4096,
            tools=tools,
            messages=messages,
        )
        # TODO: inspect response.stop_reason
        # TODO: if "tool_use" → execute tools, append results, continue loop
        # TODO: if "end_turn" → extract final answer and return
        break

    return ""


def orchestrator_subagent() -> None:
    """
    Orchestrator decomposes a task and delegates subtasks to subagent calls.
    """
    # TODO: implement orchestrator that breaks a goal into subtasks
    # TODO: call run_agent_loop (or a simpler subagent) for each subtask
    # TODO: synthesize results into a final answer
    pass


if __name__ == "__main__":
    result = run_agent_loop("TODO: replace with a real task")
    print(result)
