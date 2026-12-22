# Novex

A LeetCode-style Python practice editor. You write the whole program (read input, solve, print the answer) and it runs in the browser against test cases. No server runs your code: Python runs in the browser through Pyodide.

- 17 array problems, easy to medium, each with an "Open on LeetCode" link
- Accepted / Wrong Answer / Runtime Error / Time Limit Exceeded
- Paste any LeetCode problem to get an input format and test cases (needs AI help, see below)
- Code and solved ticks are saved in your browser

## Run locally

    pip install -r requirements.txt
    streamlit run app.py

## Deploy on Streamlit Community Cloud

1. Push this folder to a GitHub repo named `novex`.
2. Go to https://share.streamlit.io, click Create app, pick the repo, branch `main`, main file `app.py`.
3. Deploy.

## AI help

Inside claude.ai the panel uses Claude. On Streamlit it uses Groq's free plan: add this to the app's secrets (or `.streamlit/secrets.toml` locally, which git ignores):

    GROQ_API_KEY = "your-key"

The key stays on the server. Everyone using the site shares its daily quota. Without a key the AI help is off, and Run and Submit keep working.
