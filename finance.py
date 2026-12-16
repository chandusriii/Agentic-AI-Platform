"""Finance research assistant using YFinance and web search.

This is an educational market-research example, not investment advice.
"""

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools

load_dotenv()


def build_finance_agent() -> Agent:
    return Agent(
        name="Finance Research Agent",
        model=Groq(id="qwen/qwen3-32b"),
        tools=[
            YFinanceTools(
                stock_price=True,
                analyst_recommendations=True,
                company_info=True,
                company_news=True,
            ),
            DuckDuckGoTools(),
        ],
        markdown=True,
        add_datetime_to_context=True,
        instructions=[
            "Act as a financial research assistant.",
            "Use the available finance tools for current market data.",
            "State the data date and distinguish reported data from interpretation.",
            "Never present analyst opinions as guarantees or personalized financial advice.",
            "Use concise tables when they improve readability.",
        ],
    )


if __name__ == "__main__":
    agent = build_finance_agent()
    agent.print_response("Summarize Microsoft's latest available stock information and analyst recommendations.")
