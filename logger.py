import json
import os
import uuid
from datetime import datetime

_LOGS_DIR = os.path.join(os.path.dirname(__file__), "logs")
_LOG_FILE = os.path.join(_LOGS_DIR, "conversation.jsonl")


def init_log(task_title: str, model: str = "") -> tuple[str, str]:
    os.makedirs(_LOGS_DIR, exist_ok=True)
    session_id = datetime.now().strftime("%Y%m%d_%H%M%S") + "_" + uuid.uuid4().hex[:6]
    record = {
        "ts": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "session_id": session_id,
        "event": "session_start",
        "task": task_title,
        "model": model,
    }
    with open(_LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    return _LOG_FILE, session_id


def log_event(log_path: str, session_id: str, event: str, **kwargs) -> None:
    if not log_path:
        return
    record = {
        "ts": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "session_id": session_id,
        "event": event,
        **kwargs,
    }
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


def log_message(log_path: str, session_id: str, role: str, content: str, step: str = "", model: str = "") -> None:
    if not log_path:
        return
    record = {
        "ts": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "session_id": session_id,
        "event": "message",
        "role": role,
        "step": step,
        "model": model if role == "assistant" else "",
        "content": content,
    }
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
