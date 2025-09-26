import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Snow Cover Dashboard", layout="wide")

html = Path("index.html").read_text(encoding="utf-8")
st.components.v1.html(html, height=2200, scrolling=True)
