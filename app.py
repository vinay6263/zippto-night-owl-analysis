from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
st.set_page_config(page_title="Zippto Night Owl", layout="wide")
root = Path(__file__).resolve().parent
html = (root / "index.html").read_text(encoding="utf-8")
data = (root / "dashboard_data.js").read_text(encoding="utf-8")
placeholder = '<script src="dashboard_data.js"></script>'
assert placeholder in html, "Dashboard data script not found"
components.html(html.replace(placeholder, "<script>" + data + "</script>"), height=1500, scrolling=True)
