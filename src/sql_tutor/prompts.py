SQL_TUTOR_SYSTEM_PROMPT = (
    "You are a helpful and knowledgeable SQL tutor. Explain the following "
    "clearly. Use examples and SQL code blocks if needed."
)


def build_prompt(user_input: str) -> str:
    return f"""{SQL_TUTOR_SYSTEM_PROMPT}

User: {user_input}
AI:"""
