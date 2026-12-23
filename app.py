from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="CONNECTING — Christmas Bible Crossword",
    page_icon="🎄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        #MainMenu, footer, [data-testid="stHeader"] {
            display: none !important;
        }
        [data-testid="stAppViewContainer"], .stApp {
            background: #04110c;
        }
        [data-testid="stMainBlockContainer"], .block-container {
            padding: 0 !important;
            max-width: 100% !important;
        }
        iframe {
            border: none;
            display: block;
            width: 100% !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "index.html"
if not html_path.exists():
    st.error("Missing index.html — place it in the same folder as app.py.")
    st.stop()

html_content = html_path.read_text(encoding="utf-8")
components.html(html_content, height=860, scrolling=True)
