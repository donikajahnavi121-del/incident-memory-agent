# Incident Memory Agent

An on-call triage helper that uses past post-mortems (such as **INC-2023-045** and **INC-2022-112**) so engineers don't start from scratch during outages.

## How It Works
- **Hindsight Cloud:** Stores and retrieves incident memory/context from past post-mortems.
- **Groq:** Generates triage responses grounded in that retrieved context.

## Setup
1. Clone `https://github.com/donikajahnavi121-del/incident-memory-agent`.
2. Install Python dependencies and seed incidents with `seed_incidents.py`.
3. Add your API keys to a local `.env` file (never commit `.env` or keys to Git).
4. Run `agent.py` / `app.py`.
