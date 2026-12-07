"""tests/test_*.py の test_ で始まる関数をすべて実行する（pytest 不要）。

使い方:
    python tools/run_tests.py
"""

import importlib.util
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / "tests"


def main():
    sys.path.insert(0, str(TESTS))
    passed = 0
    failed = []
    for path in sorted(TESTS.glob("test_*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for name in sorted(n for n in dir(module) if n.startswith("test_")):
            start = time.perf_counter()
            try:
                getattr(module, name)()
            except Exception:
                failed.append(f"{path.name}::{name}")
                print(f"FAIL {path.name}::{name}")
                traceback.print_exc()
            else:
                passed += 1
                print(f"ok   {path.name}::{name} ({time.perf_counter() - start:.2f}s)")
    print(f"\n{passed} passed, {len(failed)} failed")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
