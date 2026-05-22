import streamlit as st
from config import MODELS, TEMPERATURE, MAX_TOKENS
from logger import init_log


def init_session() -> None:
    defaults = {
        "initialized": True,
        "current_step": 0,
        "all_step_messages": {},
        "task": None,
        "ct_steps": [],
        "model_label": list(MODELS.keys())[1],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "guardrail_enabled": True,
        "guardrail_model_label": list(MODELS.keys())[0],
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

    if "log_path" not in st.session_state:
        log_path, session_id = init_log("session", model=list(MODELS.keys())[1])
        st.session_state.log_path = log_path
        st.session_state.session_id = session_id
