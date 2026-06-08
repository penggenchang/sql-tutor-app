import importlib


def test_package_modules_import_without_model_initialization():
    modules = [
        "sql_tutor.config",
        "sql_tutor.prompts",
        "sql_tutor.presets",
        "sql_tutor.export",
        "sql_tutor.tutor",
        "sql_tutor.ui",
    ]

    for module in modules:
        importlib.import_module(module)
