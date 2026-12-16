"""Persistent user-memory example backed by Agno's SQLite database."""

from dotenv import load_dotenv
from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.groq import Groq
from rich.pretty import pprint

load_dotenv()

DATABASE = SqliteDb(db_file="agno.db")


def build_memory_agent() -> Agent:
    return Agent(
        name="Memory Assistant",
        db=DATABASE,
        model=Groq(id="qwen/qwen3-32b"),
        markdown=True,
        add_history_to_context=True,
        enable_user_memories=True,
        instructions=[
            "Use saved user memories when relevant.",
            "Do not claim to remember information unless it is available in the memory context.",
        ],
    )


def demonstrate_memory(user_id: str = "demo-user") -> None:
    agent = build_memory_agent()
    agent.print_response(
        "My name is Alex and I work as a data analyst.",
        user_id=user_id,
    )
    agent.print_response("What do you know about me?", user_id=user_id)
    print("\nStored memories:")
    pprint(agent.get_user_memories(user_id=user_id))


if __name__ == "__main__":
    demonstrate_memory()
