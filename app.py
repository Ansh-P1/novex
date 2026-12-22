import shutil
import tempfile
from pathlib import Path

import requests
import streamlit as st
import streamlit.components.v1 as components

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
# The second model is used when the first hits its free-plan limit.
MODELS = ["openai/gpt-oss-120b", "openai/gpt-oss-20b"]
MAX_CHARS = 16000   # keeps one request inside Groq's tokens-per-minute limit
MAX_ASKS = 30       # per browser session, so one visitor cannot drain the daily quota

st.set_page_config(page_title="Novex", page_icon=":material/code:", layout="wide")

# Hide Streamlit chrome so the editor gets the whole page.
st.markdown(
    """
    <style>
      #MainMenu, footer, header {visibility: hidden;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def frontend_dir() -> str:
    # Serve a folder holding only index.html, never the repo (it may hold secrets).
    return tempfile.mkdtemp(prefix="novex-")


def api_key():
    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:  # no secrets file, or no such entry
        return None


def trim(messages):
    """Keep the instructions and the newest turns within MAX_CHARS."""
    msgs = [
        {"role": m["role"], "content": str(m["content"])}
        for m in messages
        if m.get("role") in ("user", "assistant")
    ]
    while len(msgs) > 2 and sum(len(m["content"]) for m in msgs) > MAX_CHARS:
        del msgs[1]
    for m in msgs:
        m["content"] = m["content"][:MAX_CHARS]
    return msgs


def ask_groq(key, messages, want_json):
    body = {
        "messages": trim(messages),
        "max_completion_tokens": 2500,
        "reasoning_effort": "low",
        "include_reasoning": False,
    }
    if want_json:
        body["response_format"] = {"type": "json_object"}
    error = "failed"
    for model in MODELS:
        try:
            r = requests.post(
                GROQ_URL,
                headers={"Authorization": f"Bearer {key}"},
                json={**body, "model": model},
                timeout=60,
            )
        except requests.RequestException as e:
            print("Groq request failed:", type(e).__name__)
            continue
        if r.ok:
            text = r.json()["choices"][0]["message"]["content"]
            if text:
                return {"text": text}
        else:
            print("Groq error", r.status_code, r.text[:300])  # server log only
            if r.status_code == 429:
                error = "rate_limited"
    return {"error": error}


# Copied on every run, so an updated index.html is picked up without a restart.
shutil.copy(Path(__file__).parent / "index.html", Path(frontend_dir()) / "index.html")
novex = components.declare_component("novex", path=frontend_dir())
key = api_key()
state = st.session_state
request = novex(ai=bool(key), reply=state.get("reply"), key="novex", default=None)

if key and request and request.get("id") != state.get("handled"):
    state.handled = request["id"]
    state.asks = state.get("asks", 0) + 1
    if state.asks > MAX_ASKS:
        answer = {"error": "rate_limited"}
    else:
        answer = ask_groq(key, request.get("messages", []), request.get("json", False))
    state.reply = {"id": request["id"], **answer}
    st.rerun()
