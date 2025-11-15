import streamlit as st
import time
from logging_config import get_logger

logger = get_logger()

status_placeholder = st.empty()

def update_status(text, color="#00AEEF", auto_hide=False):
    """Display a single persistent floating status bar."""
    logger.debug(f"update_status called with text: {text}")
    with status_placeholder.container():
        st.markdown(
            f"""
            <div style="
                position: fixed;
                bottom: 20px;
                left: 50%;
                transform: translateX(-50%);
                background: rgba(255, 255, 255, 0.9);
                color: #111;
                border-radius: 10px;
                box-shadow: 0 4px 18px rgba(0, 0, 0, 0.15);
                padding: 0.9rem 1.6rem;
                font-size: 1.05rem;
                border-left: 6px solid {color};
                backdrop-filter: blur(8px);
                z-index: 9999;
                text-align: center;
                max-width: 600px;
                animation: fadeIn 0.3s ease forwards;
            ">
                {text}
            </div>

            <style>
            @keyframes fadeIn {{
                from {{ opacity: 0; transform: translate(-50%, 20px); }}
                to {{ opacity: 1; transform: translate(-50%, 0); }}
            }}
            @keyframes fadeOut {{
                from {{ opacity: 1; transform: translate(-50%, 0); }}
                to {{ opacity: 0; transform: translate(-50%, 20px); }}
            }}
            </style>
            """,
            unsafe_allow_html=True
        )
    if auto_hide:
        time.sleep(5)
        status_placeholder.empty()
        logger.debug("Status auto-hidden")
