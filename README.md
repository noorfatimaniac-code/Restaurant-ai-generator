# Restaurant Idea Generator

Simple LangChain + Groq + Streamlit app that suggests a restaurant name and menu items.

## Setup

1. Create a virtual environment (optional) and install deps:
   - `pip install -r requirements.txt`

2. Create a local `.env` file (DO NOT commit it) based on `.env.example`:
   - `GROQ_API_KEY=...`

3. Run:
   - `streamlit run app.py`

## Security notes

- Never hardcode API keys in code/notebooks.
- If a key was ever pushed to GitHub, treat it as compromised: rotate it and rewrite git history.
