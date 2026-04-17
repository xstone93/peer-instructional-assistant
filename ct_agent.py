import streamlit as st
from state import init_session
from sidebar import render_sidebar
from ui import render_task_header, render_step_chat, render_navigation, render_footer

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(page_title="CT Agent", layout="wide")

init_session()
render_sidebar()

# ─── Main Area ─────────────────────────────────────────────────────────────────
st.title("🧠 PIA - Computational Thinking Agent")

if st.session_state.task is None:
    st.info("Select a task from the library in the sidebar to begin.")
    st.stop()

task = st.session_state.task
ct_steps = st.session_state.ct_steps

if not ct_steps:
    st.warning("This task has no steps defined.")
    st.stop()

current_step_idx = min(st.session_state.current_step, len(ct_steps) - 1)
st.session_state.current_step = current_step_idx

render_task_header(task, current_step_idx)
render_step_chat(task, ct_steps, current_step_idx)
render_navigation(ct_steps, current_step_idx)
render_footer()
