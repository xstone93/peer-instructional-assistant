# PIA - Installation

A Streamlit-based conversational tutoring system that guides students through Computational Thinking tasks using a Socratic LLM tutor.

---

## Requirements

- Python 3.11 or higher
- At least one of the supported LLM backends (see below)

---

## Installation

### 1. Clone or download the repository

```bash
git clone <your-repo-url>
cd Conversational_Agent
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

### Secrets (API keys)

Create a file at `.streamlit/secrets.toml` in the project root:

```toml
# OpenAI (for "GPT-4o (OpenAI)")
OPENAI_API_KEY = "sk-..."

# AcademicAI (for "GPT-4o (AcademicAI)")
ACADEMIC_AI_CLIENT_ID     = "your-client-id"
ACADEMIC_AI_CLIENT_SECRET = "your-client-secret"
```

Only add the keys for the backends you intend to use. Unused entries can be omitted.

### LLM defaults

Edit `config.py` to change model behaviour:

```python
TEMPERATURE = 0.0   # 0.0 = deterministic, 1.0 = creative
MAX_TOKENS  = 1500  # Maximum tokens per LLM response
```

### Ollama (local models)

To use the Ollama backend, install [Ollama](https://ollama.com) and pull the model:

```bash
ollama pull qwen3:0.6b
```

Ollama must be running locally on `http://localhost:11434` before starting the app.

---

## Running the app

```bash
streamlit run ct_agent.py
```

The app opens in your browser at `http://localhost:8501`.

---

## Adding tasks

Place `.json` task files in the `tasks/` folder. They will appear automatically in the sidebar dropdown. See `tasks/task_robots_batteries.json` for the full format reference.

Minimum structure:

```json
{
  "title": "My Task",
  "description": "Task description shown to the student.",
  "meta": {
    "difficulty": "Beginner",
    "topic": "...",
    "estimated_time": "30 min"
  },
  "steps": [
    {
      "name": "Step 1 – Example",
      "ct_skill": "Decomposition",
      "description": "Step description.",
      "tutor_instruction": "You are a Socratic tutor. Task: {task_description}",
      "opening_message": "Welcome! Let's start with Step 1."
    }
  ]
}
```

---

## Conversation logs

All sessions are appended to `logs/conversation.jsonl` (created automatically). Each line is a JSON record:

| Field        | Description                              |
|--------------|------------------------------------------|
| `ts`         | Timestamp                                |
| `session_id` | Unique ID per session / reset            |
| `event`      | `session_start`, `message`, `step_navigation`, `session_finish` |
| `role`       | `user` or `assistant` (for messages)     |
| `step`       | Subtask name                             |
| `model`      | Model used (assistant messages only)     |
| `content`    | Message text                             |

---

## Project structure

```
ct_agent.py       # App entry point
ui.py             # Streamlit UI components
sidebar.py        # Sidebar (task selector, settings, reset)
state.py          # Session state initialisation
llm.py            # LLM provider abstraction (OpenAI, AcademicAI, Ollama)
logger.py         # JSONL conversation logger
config.py         # Models, URLs, LLM defaults
tasks/            # JSON task files
logs/             # Auto-generated conversation logs
```
