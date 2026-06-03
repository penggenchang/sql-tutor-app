from src.sql_tutor.prompts import SQL_TUTOR_SYSTEM_PROMPT, build_prompt


def test_build_prompt_contains_sql_tutor_instruction():
    prompt = build_prompt("Explain INNER JOIN.")

    assert SQL_TUTOR_SYSTEM_PROMPT in prompt
    assert "User: Explain INNER JOIN." in prompt
    assert prompt.endswith("AI:")
