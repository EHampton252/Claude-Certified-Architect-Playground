"""
Domain: Production & Optimization
Practice areas:
  - Prompt caching (cache_control breakpoints)
  - Cost estimation from usage metadata
  - Streaming for low-latency UX
  - Retry logic with exponential back-off
  - Redis-based semantic caching
  - Batching requests with the Message Batches API
  - Observability: logging latency, token counts, cache hit rates
"""

import os
import time
import logging
from dotenv import load_dotenv
import anthropic

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def with_prompt_cache(system_text: str, user_message: str) -> anthropic.types.Message:
    # TODO: add cache_control={"type": "ephemeral"} to the system prompt block
    # TODO: log response.usage.cache_read_input_tokens vs cache_creation_input_tokens
    pass  # type: ignore[return-value]


def with_retry(fn, max_attempts: int = 3, base_delay: float = 1.0):
    """Retry fn with exponential back-off on rate-limit / server errors."""
    for attempt in range(max_attempts):
        try:
            return fn()
        except anthropic.RateLimitError as e:
            if attempt == max_attempts - 1:
                raise
            delay = base_delay * (2 ** attempt)
            log.warning("Rate limited — retrying in %.1fs", delay)
            time.sleep(delay)
        except anthropic.APIStatusError as e:
            if e.status_code < 500 or attempt == max_attempts - 1:
                raise
            time.sleep(base_delay * (2 ** attempt))


def estimate_cost(usage: anthropic.types.Usage, model: str = "claude-sonnet-4-6") -> float:
    # TODO: look up per-token prices for the model and compute total cost
    # Prices at https://www.anthropic.com/pricing
    return 0.0


def batch_requests(prompts: list[str]) -> list[str]:
    # TODO: use the Message Batches API (client.messages.batches.create)
    # TODO: poll until complete, then collect results in order
    return []


if __name__ == "__main__":
    response = with_prompt_cache(
        system_text="TODO: a long, reusable system prompt to cache",
        user_message="TODO: user question",
    )
    if response:
        log.info("Cost: $%.6f", estimate_cost(response.usage))
