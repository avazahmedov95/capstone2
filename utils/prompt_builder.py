import streamlit as st
from logging_config import get_logger

logger = get_logger()

def build_prompt(base_prompt: str) -> str:
    logger.debug(f"Building prompt from base: {base_prompt}")
    temperature = st.session_state.get("temperature", 0.7)
    theme = st.session_state.get("theme", "Realistic photo")
    detail_level = st.session_state.get("detail_level", "Normal")

    detail_map = {
        "Short": "A simple artistic depiction of",
        "Normal": "A realistic and artistic image of",
        "Highly detailed": "An ultra-detailed, cinematic, photo-realistic rendering of"
    }
    base = detail_map.get(detail_level, "A photo of")
    result = f"{base} {base_prompt}, in the theme of {theme.lower()}, creativity level {temperature}"
    logger.debug(f"Built prompt: {result}")
    return result
