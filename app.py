"""
AptitudeX — Placement Aptitude Simulator
Entry point for the Streamlit app.
"""
import streamlit as st
from config import APP_TITLE, APP_ICON

# ── PAGE CONFIG ───────────────────────────────────────
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── IMPORTS AFTER PAGE CONFIG ─────────────────────────
from ui.home import render_home
from ui.game_screen import render_game
from ui.result_screen import render_result

# ── SESSION STATE DEFAULTS ────────────────────────────
if "game_started" not in st.session_state:
    st.session_state.game_started = False
if "game_complete" not in st.session_state:
    st.session_state.game_complete = False
if "selected_difficulty" not in st.session_state:
    st.session_state.selected_difficulty = "Easy"

# ── ROUTER ────────────────────────────────────────────
if st.session_state.game_complete:
    render_result()
elif st.session_state.game_started:
    render_game()
else:
    render_home()