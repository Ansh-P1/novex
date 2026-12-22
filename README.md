# Novex

A LeetCode-style Python practice editor. You write the whole program (read input, solve, print the answer) and it runs in the browser against test cases. No server runs your code: Python runs in the browser through Pyodide.

- 17 array problems, easy to medium, each with an "Open on LeetCode" link
- Accepted / Wrong Answer / Runtime Error / Time Limit Exceeded
- Paste any LeetCode problem to get an input format and test cases (needs Claude)
- Code and solved ticks are saved in your browser

## Run locally

    pip install -r requirements.txt
    streamlit run app.py

## Deploy on Streamlit Community Cloud

1. Push this folder to a GitHub repo named `novex`.
2. Go to https://share.streamlit.io, click Create app, pick the repo, branch `main`, main file `app.py`.
3. Deploy.

## Note

The "Ask Claude" panel only works inside claude.ai. Elsewhere it hides itself, and Run and Submit keep working.
