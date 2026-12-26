# AI Travel Planner

A Streamlit travel-planning prototype with a four-stage LangGraph workflow: flight-status lookup, hotel web search, itinerary generation and final synthesis. Uses Groq and PostgreSQL checkpointing. It does not make bookings or confirm fares or availability.

[Deployment URL](https://arpita-ai-travel.streamlit.app/) (public access and live provider behavior require verification).

## Local setup

Use Python 3.11 and a virtual environment.

```bash
git clone https://github.com/imarpitajaiswal/ai-travel-planner.git
cd ai-travel-planner
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run frontend.py
```

Set the following in an untracked local .env or Streamlit secrets:

- GROQ_API_KEY
- GROQ_MODEL (optional; defaults to openai/gpt-oss-120b)
- DATABASE_URL (PostgreSQL)
- TAVILY_API_KEY (hotel web search)
- AVIATIONSTACK_API_KEY (flight status)

For a flight-status lookup, include an explicit IATA route, for example DEL to BOM. Search results are evidence, not verified prices or booking availability. Missing providers are reported without fabricating results.

The interface uses an isolated random session identifier and generates exports in memory. PostgreSQL checkpoints persist workflow state, and external providers may receive trip queries. Use synthetic or non-sensitive examples. Configure access and usage limits before enabling public live inference.

Real-provider integration and browser deployment validation are pending.
