"""Web-enabled general assistant using Agno and Groq."""

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools

load_dotenv()


def build_agent() -> Agent:
    """Create a search-enabled assistant."""
    return Agent(
        name="Research Assistant",
        model=Groq(id="qwen/qwen3-32b"),
        tools=[DuckDuckGoTools()],
        markdown=True,
        add_datetime_to_context=True,
        instructions=[
            "You are a careful research assistant.",
            "Use web search when current or verifiable information is needed.",
            "Separate confirmed facts from uncertainty and cite useful source links.",
        ],
    )


if __name__ == "__main__":
    build_agent().print_response("What should a first-time visitor know before travelling to the UAE?")
