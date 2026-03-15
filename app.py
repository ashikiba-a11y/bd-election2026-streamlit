import os
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Bangladesh Election Maps", layout="wide")

st.title("Bangladesh Election Visuals")

HTML_DIR = Path("Output2")

if not HTML_DIR.exists():
    st.error("Folder 'Output2' not found. Put your HTML files inside Output2/")
    st.stop()

html_files = sorted([f for f in HTML_DIR.glob("*.html")])

if not html_files:
    st.warning("No HTML files found inside Output2/")
    st.stop()

selected_file = st.sidebar.selectbox(
    "Choose a visual",
    html_files,
    format_func=lambda x: x.name
)

st.write(f"Showing: **{selected_file.name}**")

with open(selected_file, "r", encoding="utf-8") as f:
    html_content = f.read()

components.html(html_content, height=900, scrolling=True)