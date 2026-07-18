def simple_response(user_input: str, system_prompt: str) -> str:
    return f"[{system_prompt.strip()}]\nUser said: {user_input}"
