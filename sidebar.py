import json
import os

import streamlit as st

from config import MODELS
from logger import init_log

_TASKS_DIR = os.path.join(os.path.dirname(__file__), "tasks")


def _list_task_files() -> list[str]:
    """Return sorted list of .json filenames in the tasks/ folder."""
    if not os.path.isdir(_TASKS_DIR):
        return []
    return sorted(f for f in os.listdir(_TASKS_DIR) if f.endswith(".json"))


def render_sidebar() -> None:
    with st.sidebar:
        st.title("PIA")
        st.caption("Your Peer Instructional Assistant")

        st.subheader("📂 Task")

        uploaded_file = st.file_uploader("Upload task JSON", type="json")

        if uploaded_file is not None:
            try:
                task_data = json.loads(uploaded_file.read())
                current_task = st.session_state.get("task") or {}
                if current_task.get("title") != task_data.get("title"):
                    st.session_state.task = task_data
                    st.session_state.ct_steps = task_data.get("steps", [])
                    st.session_state.current_step = 0
                    st.session_state.all_step_messages = {}
                    st.rerun()
            except (json.JSONDecodeError, Exception) as e:
                st.error(f"Could not load uploaded task: {e}")
        else:
            task_files = _list_task_files()
            if task_files:
                selected_file = st.selectbox(
                    "Or select from library",
                    task_files,
                )
                path = os.path.join(_TASKS_DIR, selected_file)
                try:
                    with open(path, "r", encoding="utf-8") as f:
                        task_data = json.load(f)
                    current_task = st.session_state.get("task") or {}
                    if current_task.get("title") != task_data.get("title"):
                        st.session_state.task = task_data
                        st.session_state.ct_steps = task_data.get("steps", [])
                        st.session_state.current_step = 0
                        st.session_state.all_step_messages = {}
                        st.rerun()
                except (OSError, json.JSONDecodeError) as e:
                    st.error(f"Could not load task: {e}")

        st.divider()

        # Model Config
        st.subheader("⚙️ Settings")
        st.session_state.model_label = st.selectbox(
            "Model",
            list(MODELS.keys()),
            index=list(MODELS.keys()).index(st.session_state.model_label),
        )
        st.session_state.temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=2.0,
            value=st.session_state.temperature,
            step=0.05,
            help="Higher = more creative · Lower = more deterministic",
        )
        st.divider()

        # Reset 
        if st.button("🔄 Reset Session", use_container_width=True):
            task = st.session_state.get("task") or {}
            log_path, session_id = init_log(
                task.get("title", "session"),
                model=st.session_state.get("model_label", ""),
            )
            st.session_state.current_step = 0
            st.session_state.all_step_messages = {}
            st.session_state.log_path = log_path
            st.session_state.session_id = session_id
            st.rerun()
