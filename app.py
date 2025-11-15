import streamlit as st
from dotenv import load_dotenv
from ui.sidebar import sidebar_settings
from ui.status_bar import update_status
from ui.recorder_ui import recorder_block
from ui.upload_ui import upload_block

from logging_config import get_logger
logger = get_logger()

# === Load environment ===
logger.info("Loading .env and environment variables")
load_dotenv()

# === Page config ===
logger.info("Setting Streamlit page config")
st.set_page_config(page_title="🎨 Voice → Image Studio", layout="wide")

# === Header ===
st.markdown("""
# 🤖 Voice → Image Studio  
🎙️ Speak naturally — and watch your **voice turn into art**.  
Powered by **OpenAI Whisper** 🧠 + **DALL·E 3** 🎨  
---
""")

# === Sidebar (settings only) ===
logger.info("Rendering sidebar settings")
sidebar_settings()

# === Mode selection — now in MAIN area ===
col1, col2 = st.columns(2)
with col1:
    record_mode = st.button("🎙️ Record Audio", use_container_width=True)
with col2:
    upload_mode = st.button("📂 Upload File", use_container_width=True)

if record_mode:
    logger.info("User selected Record mode")
    st.session_state["mode"] = "record"
elif upload_mode:
    logger.info("User selected Upload mode")
    st.session_state["mode"] = "upload"

# === Mode routing ===
mode = st.session_state.get("mode")

logger.debug(f"Current mode: {mode}")
if mode == "record":
    recorder_block(update_status)
elif mode == "upload":
    upload_block(update_status)
else:
    st.info("👆 Choose 'Record Audio' or 'Upload File' to start.")
