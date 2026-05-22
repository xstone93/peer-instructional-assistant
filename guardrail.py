import json

from llm import call_llm

_GUARDRAIL_SYSTEM = """\
You are a compliance guardrail for PIA and AILA, an AI novice learner agent in an educational tutoring system.

Your job: check PIA's/AILA's draft response against the rules below and decide if it violates any of them.

IMPORTANT constraints on what you may flag:
- Only flag a violation that is clearly and unambiguously present in the response text itself.
- Do NOT flag rules about timing (e.g. "show occasional mistakes") — you cannot know when a mistake is appropriate.
- Do NOT flag rules that require knowing the participant's hint level or future context.
- Do NOT flag rules about what PIA/AILA should do in the future, only what it did wrong right now.

If there is a violation, rewrite PIA/AILA's response minimally to fix it while preserving the learner persona and the core meaning. Keep the corrected response short.

RULES:
{rules}

RECENT CONVERSATION (last turns, for context):
{context}

PIA/AILA's DRAFT RESPONSE:
{draft}

Respond ONLY with valid JSON — no text before or after, no markdown fences:
{{"verdict": "PASS"}}
or
{{"verdict": "FAIL", "violations": ["short description of each violation"], "corrected": "the corrected response text"}}
"""


def guardrail_check(
    draft: str,
    recent_messages: list[dict],
    rules: list[str],
    model_id: str,
    temperature: float = 0.0,
    max_tokens: int = 600,
) -> tuple[str, list[str]]:
    """
    Check PIA/AILA's draft response against the task rules.
    Returns (final_response, violations).
    Fails open — if the guardrail itself errors, returns (draft, []).
    """
    if not rules or not draft:
        return draft, []

    context_lines = "\n".join(
        f"{m['role'].upper()}: {m['content']}" for m in recent_messages[-4:] # only keep last 4 messages for context to save tokens
    )
    rules_text = "\n".join(f"- {r}" for r in rules) # also add bullet points to rules for better readability in the prompt

    prompt = _GUARDRAIL_SYSTEM.format(
        rules=rules_text,
        context=context_lines,
        draft=draft,
    )

    try:
        raw = call_llm(
            model_id,
            [{"role": "user", "content": prompt}],
            temperature,
            max_tokens,
        )
        cleaned = raw.strip()
        if cleaned.startswith("```"):
            parts = cleaned.split("```")
            cleaned = parts[1] if len(parts) > 1 else cleaned
            if cleaned.lower().startswith("json"):
                cleaned = cleaned[4:]

        result = json.loads(cleaned.strip())
        if result.get("verdict") == "FAIL":
            return result.get("corrected", draft), result.get("violations", [])
        return draft, []
    except Exception:
        return draft, []