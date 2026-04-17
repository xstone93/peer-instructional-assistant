import streamlit as st

from config import MODELS
from llm import call_llm
from logger import log_message, log_event


def render_task_header(task: dict, current_step_idx: int) -> None:
    with st.expander(f"📋 {task.get('title', 'Task')}", expanded=(current_step_idx == 0)):
        st.subheader(task.get("title", "Task"))

        meta = task.get("meta", {}) if isinstance(task.get("meta"), dict) else {}
        difficulty = meta.get("difficulty", "")
        topic = meta.get("topic", "")
        estimated_time = meta.get("estimated_time", "")

        if difficulty:
            st.caption(f"🎯 **Difficulty:** {difficulty}")
        if topic:
            st.caption(f"📚 **Topic:** {topic}")
        if estimated_time:
            st.caption(f"⏱️ **Estimated Time:** {estimated_time}")

        st.markdown("---")
        st.markdown(task.get("description", ""))

        remaining_meta = {k: v for k, v in meta.items()
                          if k not in ("difficulty", "topic", "estimated_time") and isinstance(v, list)}
        
        for k, v in remaining_meta.items():
            st.markdown(f"**{k.replace('_', ' ').title()}:**")
            for item in v:
                st.markdown(f"- {item}")


def render_step_chat(task: dict, ct_steps: list, current_step_idx: int) -> None:
    total_steps = len(ct_steps)
    current_step = ct_steps[current_step_idx]
    step_name = current_step.get("name", f"Step {current_step_idx + 1}")
    opening_msg = current_step.get("opening_message", "Let's work on this step together.")
    tutor_template = current_step.get(
        "tutor_instruction", "You are a helpful tutor. Task: {task_description}"
    )

    task_description = task.get("description", "No description provided.")

    tutor_instruction = tutor_template.replace("{task_description}", task_description)

    st.subheader(f"Step {current_step_idx + 1}/{total_steps}: {step_name}")

    # Initialise step messages with the opening message if empty
    if current_step_idx not in st.session_state.all_step_messages:
        st.session_state.all_step_messages[current_step_idx] = [
            {"role": "assistant", "content": opening_msg}
        ]

    step_messages = st.session_state.all_step_messages[current_step_idx]

    # Render chat history
    for msg in step_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    user_input = st.chat_input(f"Your response for '{step_name}'…")
    temperature = st.session_state.temperature
    max_tokens = st.session_state.max_tokens

    if user_input:
        step_messages.append({"role": "user", "content": user_input})
        log_message(st.session_state.get("log_path", ""), st.session_state.get("session_id", ""), "user", user_input, step_name)
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.spinner("Thinking…"):
            try:
                llm_messages = [{"role": "system", "content": tutor_instruction}] + step_messages
                reply = call_llm(
                    MODELS[st.session_state.model_label],
                    llm_messages,
                    temperature,
                    max_tokens,
                )
            except Exception as e:
                reply = f"Error: {e}"

        step_messages.append({"role": "assistant", "content": reply})
        log_message(st.session_state.get("log_path", ""), st.session_state.get("session_id", ""), "assistant", reply, step_name, model=st.session_state.model_label)
        st.session_state.all_step_messages[current_step_idx] = step_messages

        with st.chat_message("assistant"):
            st.markdown(reply)

        st.rerun()


def render_navigation(ct_steps: list, current_step_idx: int) -> None:
    total_steps = len(ct_steps)
    st.divider()
    nav_left, nav_center, nav_right = st.columns([1, 3, 1])

    with nav_left:
        if current_step_idx > 0:
            if st.button("⬅️ Previous Subtask", use_container_width=True):
                log_event(st.session_state.get("log_path", ""), st.session_state.get("session_id", ""),
                          "step_navigation", direction="previous",
                          from_step=ct_steps[current_step_idx].get("name", f"Step {current_step_idx + 1}"),
                          to_step=ct_steps[current_step_idx - 1].get("name", f"Step {current_step_idx}"))
                st.session_state.current_step -= 1
                st.rerun()

    with nav_center:
        st.caption(f"Step {current_step_idx + 1} of {total_steps}")

    with nav_right:
        if current_step_idx < total_steps - 1:
            if st.button("Next Subtask ➡️", use_container_width=True):
                log_event(st.session_state.get("log_path", ""), st.session_state.get("session_id", ""),
                          "step_navigation", direction="next",
                          from_step=ct_steps[current_step_idx].get("name", f"Step {current_step_idx + 1}"),
                          to_step=ct_steps[current_step_idx + 1].get("name", f"Step {current_step_idx + 2}"))
                st.session_state.current_step += 1
                st.rerun()
        else:
            if st.button("🎉 Finish!", use_container_width=True):
                log_event(st.session_state.get("log_path", ""), st.session_state.get("session_id", ""),
                          "session_finish", last_step=ct_steps[current_step_idx].get("name", f"Step {current_step_idx + 1}"))
                st.balloons()
                st.success(
                    "🎉 Congratulations! You've completed all Computational Thinking steps. "
                    "Scroll up to review your work, or reset to try a new task."
                )


def render_footer() -> None:
    st.markdown(
        """
        <style>
        .footer {
            position: fixed; bottom: 0; left: 0; width: 100vw;
            padding: 0.6em; font-size: 0.82em;
            text-align: center; z-index: 100; color: #888;
        }
        .block-container { padding-bottom: 4.5em; }
        </style>
        <div class="footer">
            Built with ❤️ using Streamlit by Alexander Steinmaurer · 2026
        </div>
        """,
        unsafe_allow_html=True,
    )
