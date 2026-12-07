import importlib.util
from pathlib import Path

LIB = Path(__file__).resolve().parent.parent / "python"


def load(rel):
    path = LIB / rel
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
