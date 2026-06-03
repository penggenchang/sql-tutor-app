from src.sql_tutor.export import export_chat_history


def test_export_chat_history_writes_history_to_file(tmp_path):
    export_path = tmp_path / "chat_history.txt"
    history = [
        "Q: Select all employees.\nA: SELECT * FROM employees;\n",
        "Q: Explain GROUP BY.\nA: GROUP BY aggregates rows.\n",
    ]

    returned_path = export_chat_history(history, export_path)

    assert returned_path == str(export_path)
    assert export_path.read_text(encoding="utf-8") == "".join(history)
