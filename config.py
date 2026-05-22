MODELS = {
    "GPT-4o (OpenAI)": "openai:gpt-4o",
    "GPT-4o (AcademicAI)": "academicai:gpt-4o",
    "GPT-5 (AcademicAI)": "academicai:gpt-5",
    "GPT-5 mini (AcademicAI)": "academicai:gpt-5-mini",
    "GPT-5 nano (AcademicAI)": "academicai:gpt-5-nano",
    # Local Ollama
    "Mistral (Ollama)": "ollama:mistral",
    # Tailscale Ollama
    "Qwen3.5 122B (Tailscale)": "tailscale:qwen3.5:122b",
    "Qwen3 14B (Tailscale)": "tailscale:qwen3:14b",
    "Qwen3-Coder 30B (Tailscale)": "tailscale:qwen3-coder:30b",
    "Qwen3-VL 32B (Tailscale)": "tailscale:qwen3-vl:32b",
    "Qwen2.5 32B (Tailscale)": "tailscale:qwen2.5:32b",
    "Llama3.3 70B (Tailscale)": "tailscale:llama3.3:70b",
    "Llama3.1 8B Instruct (Tailscale)": "tailscale:llama3.1:8b-instruct-q4_K_M",
    "Llama3.1 8B (Tailscale)": "tailscale:llama3.1:8b",
    "Gemma3 27B (Tailscale)": "tailscale:gemma3:27b",
    "Gemma3 4B (Tailscale)": "tailscale:gemma3:4b",
    "DeepSeek-R1 14B (Tailscale)": "tailscale:deepseek-r1:14b",
    "Mistral Small 3.2 24B (Tailscale)": "tailscale:mistral-small3.2:24b",
    "Mistral 7B (Tailscale)": "tailscale:mistral:7b",
    "GLM-4.7 Flash (Tailscale)": "tailscale:glm-4.7-flash:latest",
    "GPT-OSS 120B (Tailscale)": "tailscale:gpt-oss:120b",
    "TranslateGemma (Tailscale)": "tailscale:translategemma:latest",
}

OLLAMA_BASE_URL = "http://localhost:11434/v1"
TAILSCALE_OLLAMA_BASE_URL = "http://100.78.4.119:11434/v1"
ACADEMIC_AI_BASE_URL = "https://it-u-api.academic-ai.at"

# LLM defaults
TEMPERATURE = 0.0
MAX_TOKENS = 1500
