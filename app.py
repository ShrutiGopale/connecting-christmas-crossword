from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="CONNECTING — Christmas Bible Crossword",
    page_icon="🎄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Style-only st.html goes into Streamlit's event container without taking up layout space
st.html(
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
        }
    </style>
    """
)

html_path = Path(__file__).parent / "index.html"
if not html_path.exists():
    st.error("Missing index.html — place it in the same folder as app.py.")
    st.stop()

st.iframe(
    html_path,
    width="stretch",
    height=880,
    alt="CONNECTING Christmas Bible Crossword",
)