
import streamlit as st
from pathlib import Path


def load_styles():
    """Load the external CSS stylesheet."""

    css_path = Path(__file__).parent / "style.css"

    if css_path.exists():

        with open(css_path, "r", encoding="utf-8") as css_file:
            css = css_file.read()

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )

    else:
        st.warning(
            "style.css was not found. Please check that it is "
            "in the same folder as app.py."
        )
