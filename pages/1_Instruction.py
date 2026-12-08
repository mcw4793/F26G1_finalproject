from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Instruction",
    page_icon="📖",
    layout="wide"
)

html_path = Path(__file__).resolve().parent.parent / "index.html"
html_code = html_path.read_text(encoding="utf-8")

html_code = html_code.replace(
    'go("home");',
    'go("instruction");'
)

components.html(
    html_code,
    height=1100,
    scrolling=True
)
