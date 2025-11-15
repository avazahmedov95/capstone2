import streamlit as st
from logging_config import get_logger

logger = get_logger()

def sidebar_settings():
    """Renders sidebar with settings and image history (no mode buttons)."""

    logger.info("Rendering sidebar settings")
    st.sidebar.header("⚙️ Settings")

    # --- Settings ---
    st.session_state["temperature"] = st.sidebar.slider(
        "🎛 Creativity (Temperature)",
        0.0, 1.0, st.session_state.get("temperature", 0.7), 0.1
    )

    st.session_state["theme"] = st.sidebar.selectbox(
        "🎨 Theme",
        [
            "Realistic photo",
            "Fantasy art",
            "Cyberpunk world",
            "Watercolor painting",
            "Oil painting",
            "Anime style",
            "Minimalist design",
            "Digital art",
            "3D render"
        ],
        index=0
    )

    st.session_state["detail_level"] = st.sidebar.radio(
        "🧠 Prompt Detail Level",
        ["Short", "Normal", "Highly detailed"],
        index=1
    )

    st.sidebar.markdown("---")

    # --- History ---
    st.sidebar.header("🕘 History")

    if "history" not in st.session_state:
        st.session_state["history"] = []

    if len(st.session_state["history"]) == 0:
        st.sidebar.info("No requests yet.")
    else:
        for entry in reversed(st.session_state["history"]):
            st.sidebar.image(
                entry["thumbnail"],
                caption=entry["style"],
                use_container_width=True
            )

    st.sidebar.markdown("---")

    # --- Clear history button ---
    if st.sidebar.button("🗑 Clear History", use_container_width=True):
        st.session_state["history"].clear()
        st.sidebar.success("History cleared ✅")
        logger.info("History cleared by user")
    return st.session_state.get("mode", None)
