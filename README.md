# ✈️ AI Travel Planner (Multi-Agent Architecture)

[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/downloads/release/python-3110/)
[![Streamlit App](https://img.shields.io/badge/Streamlit-Live_App-FF4B4B?logo=streamlit&logoColor=white)](https://arpita-ai-travel.streamlit.app/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-orange.svg)](https://python.langchain.com/docs/langgraph)
[![Groq](https://img.shields.io/badge/Powered%20by-Groq%20%7C%20GPT--OSS-8A2BE2?style=flat)](https://groq.com/)

A Streamlit **multi-stage travel-planning prototype** using LangGraph. Four specialized workflow stages gather flight-status and hotel-search evidence, develop itinerary suggestions and synthesize a final travel plan. The workflow does not make bookings or confirm fares or availability.

🔗 **[Live Application](https://arpita-ai-travel.streamlit.app/)** — public interface verified on 26 December 2026; real-provider end-to-end testing remains pending.

---

## 🧠 The Architecture (Agentic Workflow)

This system demonstrates task-specific workflow stages that share conversation state.

1. ✈️ **Flight Agent:** Uses available AviationStack flight-status information; no pricing or availability guarantee.
2. 🏨 **Hotel Agent:** Uses Tavily web search to retrieve accommodation-related evidence.
3. 🗓️ **Itinerary Agent:** Combines available evidence with day-by-day itinerary suggestions.
4. 🤖 **Final Agent:** Synthesizes the final travel plan, with in-memory Markdown and PDF export.

```text
Non-sensitive Trip Description
          │
          ▼
    Flight-status lookup
          │
          ▼
     Hotel web search
          │
          ▼
     Itinerary stage
          │
          ▼
     Final synthesis
          │
          ▼
 Streamlit / PDF / Markdown

LangGraph State → PostgreSQL Checkpoints
Each browser session uses an isolated identifier.
```

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit (custom dark mode UI)
* **Orchestration:** LangGraph (stateful workflow)
* **LLM:** Groq GPT-OSS 120B by default (configurable)
* **Database / Memory:** PostgreSQL workflow checkpoints
* **Tools:** Tavily Search API, AviationStack API
* **Export:** In-memory PDF and Markdown

---

## 🚀 Local Installation & Setup

### 1. Prerequisites

* Python 3.11 and a virtual environment
* A configured PostgreSQL database
* Groq, Tavily and AviationStack API credentials

### 2. Clone & Install

Use Python 3.11 and a virtual environment.

```bash
git clone https://github.com/imarpitajaiswal/ai-travel-planner.git
cd ai-travel-planner
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Set values in an untracked local .env or Streamlit secrets:

- GROQ_API_KEY
- GROQ_MODEL (optional; defaults to openai/gpt-oss-120b)
- DATABASE_URL (PostgreSQL)
- TAVILY_API_KEY (hotel web search)
- AVIATIONSTACK_API_KEY (flight status)

### 4. Run the Application

```bash
streamlit run frontend.py
```

### 5. Example Usage

For a flight-status lookup, include an explicit IATA route, for example DEL to BOM. Search results are evidence, not verified prices or booking availability. Missing providers are reported without fabricating results.

---

## 🔐 Privacy, Configuration & Testing

The interface uses an isolated random session identifier and generates exports in memory. PostgreSQL checkpoints persist workflow state, and external providers may receive trip queries. Use synthetic or non-sensitive examples. Configure access and usage limits before enabling public live inference.

The Streamlit interface was verified to open without a login redirect. Real-provider integration, generated travel plans and export behavior still require end-to-end verification. Community Cloud may put inactive apps to sleep; use the wake button when shown.
