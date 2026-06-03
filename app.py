from pathlib import Path
import sys


ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from sql_tutor.config import Settings
from sql_tutor.llm_engine import LlamaCppEngine
from sql_tutor.tutor import SqlTutor
from sql_tutor.ui import build_ui


def main() -> None:
    print("starting app.py")

    settings = Settings.from_env()
    engine = LlamaCppEngine(settings=settings)
    tutor = SqlTutor(engine=engine, max_tokens=settings.max_tokens)
    demo = build_ui(tutor=tutor)

    demo.launch(server_name=settings.server_name, server_port=settings.server_port)


if __name__ == "__main__":
    main()
