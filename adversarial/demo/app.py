"""TradingAgents public replay. The viewer's browser evaluates the evidence."""
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="TradingAgents · Robustness Lab", layout="wide")
st.html("<style>.block-container{padding:3.6rem 0 0;max-width:none}</style>")
st.iframe(Path(__file__).resolve().parents[2] / "index.html", height="content")
