# Agentic AI Platform

A collection of practical AI agents built with **Agno**, LLM providers, external tools, persistent memory, multi-agent teams, and Streamlit.

This repository brings together the learning modules represented in the public `agentic_agno` reference project, including its YouTube Analyzer. The implementations here are independently organized and adapted for this portfolio repository.

## Modules

| File | Purpose |
|---|---|
| `agent.py` | Web-enabled assistant using DuckDuckGo search |
| `finance.py` | Finance research agent using YFinance and web search |
| `memory.py` | Persistent user-memory example backed by SQLite |
| `team.py` | Multi-agent team that answers in multiple languages |
| `youtube_analyzer.py` | YouTube video analysis agent using Agno YouTube tools |
| `ui.py` | Streamlit interface for the YouTube Analyzer |

## Architecture

- **Agent framework:** Agno
- **LLM providers:** OpenAI and Groq
- **Tools:** YouTube, DuckDuckGo, YFinance
- **Memory/database:** SQLite
- **Interface:** Streamlit

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/chandusriii/Agentic-AI-Platform.git
   cd Agentic-AI-Platform
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS/Linux
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file from the example and add the API keys you need:
   ```bash
   cp .env.example .env
   ```
   On Windows, create the copy manually if `cp` is unavailable.

## Run the YouTube Analyzer

```bash
streamlit run ui.py
```

Paste a public YouTube video URL and select **Analyze Video**. The agent uses Agno's YouTube tools and an OpenAI model to produce a structured analysis. Video transcript/tool availability may depend on the video and YouTube access.

## Run the other examples

```bash
python agent.py
python finance.py
python memory.py
python team.py
```

Set the matching provider key in `.env` before running each module:
- `GROQ_API_KEY` for the Groq-powered examples.
- `OPENAI_API_KEY` for the YouTube Analyzer.

## Configuration and safety

- Never commit your real `.env` file or API keys.
- The memory example writes to a local `agno.db` SQLite database.
- Memory is not automatically cleared at startup; use the explicit reset helper in `memory.py` only when you intend to delete stored memory data.

## Reference and attribution

Learning reference: [shradha-khapra/agentic_agno](https://github.com/shradha-khapra/agentic_agno).

This repository is an independently organized educational adaptation of the concepts and module layout in that public reference. It is not the upstream project. Please review the upstream repository's terms and licensing before reusing its original code or assets.

## Roadmap

- Add automated tests and structured error handling.
- Add transcript export and downloadable analysis reports.
- Add agent observability and usage/cost tracking.
- Add deployment configuration for Streamlit Community Cloud.
