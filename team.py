"""A coordinated Agno team that produces answers in three languages."""

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.team import Team

load_dotenv()


def build_language_team() -> Team:
    english_agent = Agent(
        name="English Agent",
        role="Answer the user's question clearly in English.",
    )
    chinese_agent = Agent(
        name="Chinese Agent",
        role="Answer the user's question clearly in Simplified Chinese.",
    )
    hindi_agent = Agent(
        name="Hindi Agent",
        role="Answer the user's question clearly in Hindi.",
    )

    return Team(
        name="Multilingual Answer Team",
        members=[english_agent, chinese_agent, hindi_agent],
        model=Groq(id="qwen/qwen3-32b"),
        markdown=True,
        show_members_responses=True,
        instructions=[
            "Ask every member agent to answer the same user query.",
            "Do not route the request to only one member.",
            "Present each member's answer under a clear language heading.",
        ],
    )


if __name__ == "__main__":
    build_language_team().print_response("What is the capital of India?")
