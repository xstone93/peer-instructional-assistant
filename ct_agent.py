import streamlit as st
from state import init_session
from sidebar import render_sidebar
from ui import render_task_header, render_step_chat, render_navigation, render_footer

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(page_title="CT Agent", layout="wide", initial_sidebar_state="collapsed")

init_session()
render_sidebar()

# ─── Main Area ─────────────────────────────────────────────────────────────────
_task = st.session_state.get("task")
if _task:
    _agents = _task.get("agents") or {}
    _primary = _agents.get("primary", {}) if isinstance(_agents, dict) else {}
    _name = _primary.get("name") or ("AILA" if _task.get("agent_role") == "learner" else "PIA")
    _role_label = {"tutor": "Tutoring Agent", "learner": "Learner Agent"}.get(
        _task.get("agent_role", ""), "CT Agent"
    )
    st.title(f"\U0001f9e0 {_name} \u2013 {_role_label}")
else:
    st.title("\U0001f9e0 CT Agent")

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
