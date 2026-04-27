import requests
import streamlit as st
from openai import OpenAI

from config import ACADEMIC_AI_BASE_URL, MODELS, OLLAMA_BASE_URL, TAILSCALE_OLLAMA_BASE_URL

openai_client = OpenAI(api_key=st.secrets.get("OPENAI_API_KEY", ""))
ollama_client = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")
tailscale_client = OpenAI(base_url=TAILSCALE_OLLAMA_BASE_URL, api_key="ollama")


def _call_academicai(model_id: str, messages: list, temperature: float, max_tokens: int) -> str:
    url = f"{ACADEMIC_AI_BASE_URL}/api/v1/llm/chat"
    headers = {
        "X-Client-ID": st.secrets.get("ACADEMIC_AI_CLIENT_ID", ""),
        "X-Client-Secret": st.secrets.get("ACADEMIC_AI_CLIENT_SECRET", ""),
        "Content-Type": "application/json",
    }

    # AcademicAI only accepts "user" / "assistant" roles.
    # Extract the system message and inject it into the first user turn.
    filtered: list[dict] = []
    system_content: str = ""
    for msg in messages:
        if msg["role"] == "system":
            system_content = msg["content"]
        else:
            filtered.append(dict(msg))

    if system_content and filtered:
        first_user_idx = next((i for i, m in enumerate(filtered) if m["role"] == "user"), None)
        if first_user_idx is not None:
            filtered[first_user_idx]["content"] = (
                f"[Instructions: {system_content}]\n\n{filtered[first_user_idx]['content']}"
            )

    payload = {
        "model": model_id,
        "messages": filtered,
        "temperature": temperature,
        "maxTokens": max_tokens,
    }
    response = requests.post(url, headers=headers, json=payload, timeout=30)
    if not response.ok:
        raise RuntimeError(
            f"AcademicAI {response.status_code}: {response.text}"
        )
    return response.json()["data"]["content"]


def call_llm(model_id: str, messages: list, temperature: float, max_tokens: int) -> str:
    provider, _, model = model_id.partition(":")
    if provider == "openai":
        response = openai_client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content
    elif provider == "academicai":
        return _call_academicai(model, messages, temperature, max_tokens)
    elif provider == "tailscale":
        tailscale_model = model_id[len("tailscale:"):]
        response = tailscale_client.chat.completions.create(
            model=tailscale_model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content
    else:
        # ollama — model_id is "ollama:qwen3:0.6b", so remainder includes second colon
        ollama_model = model_id[len("ollama:"):]
        response = ollama_client.chat.completions.create(
            model=ollama_model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content
