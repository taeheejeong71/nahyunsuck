from pathlib import Path

import streamlit as st
from streamlit.components.v1 import html

st.set_page_config(page_title="붉은 안개의 밤", page_icon="🌙", layout="wide")

st.markdown(
    """
    <style>
        .stApp { background: #0d0910; }
        [data-testid="stHeader"] { display: none; }
        [data-testid="stMainBlockContainer"] {
            padding: 0;
            max-width: 100%;
        }
        iframe[title="streamlit.components.v1.html"] {
            display: block;
            width: 100%;
            height: 100dvh;
            border: 0;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

GAME_FILE = Path(__file__).resolve().with_name("scarlet-clear-results.html")

if not GAME_FILE.is_file():
    st.error(f"{GAME_FILE.name} 파일을 app.py와 같은 폴더에 넣어 주세요.")
    st.stop()

html(GAME_FILE.read_text(encoding="utf-8"), height=820, scrolling=False)
