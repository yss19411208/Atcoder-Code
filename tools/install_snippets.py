"""生成済みのスニペットを VS Code のユーザー設定にコピーし、どのフォルダでも使えるようにする。

使い方:
    git pull
    python tools/install_snippets.py
"""

import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / ".vscode" / "atcoder.code-snippets"


def snippet_dirs():
    home = Path.home()
    if sys.platform.startswith("win"):
        base = Path(os.environ.get("APPDATA", home / "AppData" / "Roaming"))
    elif sys.platform == "darwin":
        base = home / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME", home / ".config"))
    for app in ("Code", "Code - Insiders", "Cursor", "VSCodium"):
        user = base / app / "User"
        if user.exists():
            yield user / "snippets"


def main():
    if not SRC.exists():
        raise SystemExit("先に python tools/build.py を実行してください")
    dirs = list(snippet_dirs())
    if not dirs:
        raise SystemExit("VS Code のユーザー設定フォルダが見つかりませんでした")
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SRC, d / SRC.name)
        print(f"コピーしました: {d / SRC.name}")


if __name__ == "__main__":
    main()
