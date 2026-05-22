import json
import os

import streamlit as st

from config import MODELS
from logger import init_log

_TASKS_DIR = os.path.join(os.path.dirname(__file__), "tasks")


def _list_tasks() -> list[tuple[str, str, str]]:
    """Return sorted list of (filename, title, agent_role) for each task JSON in the tasks/ folder."""
    if not os.path.isdir(_TASKS_DIR):
        return []
    result = []
    for filename in sorted(f for f in os.listdir(_TASKS_DIR) if f.endswith(".json")):
        path = os.path.join(_TASKS_DIR, filename)
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            title = data.get("title", filename)
            role = data.get("agent_role", "")
        except (OSError, json.JSONDecodeError):
            title = filename
            role = ""
        result.append((filename, title, role))
    return result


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
            tasks = _list_tasks()
            if tasks:
                _ROLE_BADGE = {"tutor": " [PIA]", "learner": " [AILA]"}
                task_filenames = [f for f, _, _ in tasks]
                title_map = {f: t for f, t, _ in tasks}
                role_map = {f: r for f, _, r in tasks}
                selected_file = st.selectbox(
                    "Or select from library",
                    task_filenames,
                    format_func=lambda f: title_map.get(f, f) + _ROLE_BADGE.get(role_map.get(f, ""), ""),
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
        
        st.session_state.guardrail_enabled = st.toggle(
            "🛡️ Enable Guardrail",
            value=st.session_state.guardrail_enabled,
            help="A second LLM call checks each PIA/AILA response for rule violations before showing it.",
        )
        if st.session_state.guardrail_enabled:
            st.session_state.guardrail_model_label = st.selectbox(
                "Guardrail Model",
                list(MODELS.keys()),
                index=list(MODELS.keys()).index(st.session_state.guardrail_model_label),
                help="Use a fast/cheap model here — GPT-4o recommended.",
            )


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
