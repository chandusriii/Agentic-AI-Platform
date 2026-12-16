"""YouTube video analysis agent powered by Agno and OpenAI."""

from textwrap import dedent

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.openai import OpenAIResponses
from agno.tools.youtube import YouTubeTools

load_dotenv()


def build_youtube_agent() -> Agent:
    """Build an agent that analyzes accessible YouTube videos."""
    return Agent(
        name="YouTube Video Analyst",
        model=OpenAIResponses(id="gpt-5.2"),
        tools=[YouTubeTools()],
        markdown=True,
        add_datetime_to_context=True,
        instructions=dedent(
            """
            You are a precise YouTube content analyst.

            For the supplied YouTube URL:
            1. Retrieve and inspect available video information and transcript content
               using your tools. If transcript access fails, explain the limitation.
            2. Start with the video title, creator (if available), duration (if available),
               and a concise overview.
            3. Organize the content into meaningful sections in viewing order.
            4. Include timestamps only when they are supported by the source/tool output.
               Never invent timestamps or claim precision you cannot verify.
            5. Explain the central ideas, important examples, demonstrations, and
               practical takeaways.
            6. Finish with a short summary and suggested follow-up questions.

            Use descriptive headings and readable Markdown. Be comprehensive without
            repeating the transcript. Clearly label unavailable metadata or uncertain
            details rather than guessing.
            """
        ),
    )


if __name__ == "__main__":
    agent = build_youtube_agent()
    agent.print_response(
        "Analyze this video: https://www.youtube.com/watch?v=JkaxUblCGz0",
        stream=True,
    )
