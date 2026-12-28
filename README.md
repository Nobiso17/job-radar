# Job radar

    uv sync                        # creates .venv and installs everything
    uv run python radar.py          # pull and filter openings (no key needed)
    uv run streamlit run app.py     # ranked list, application tracking, skill gaps

Optional, uses your OpenRouter free requests (one per job):

    export OPENROUTER_API_KEY=...
    uv run python review.py 10

Edit config.py to change companies, titles, locations or skills.
resume.txt (contact header removed) is sent to the model provider by review.py.
