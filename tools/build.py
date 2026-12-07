"""python/ 以下のライブラリから README の一覧と VS Code スニペットを生成する。

使い方:
    python tools/build.py          生成して上書き
    python tools/build.py --check  生成結果が最新か確認だけする（差分があれば終了コード 1）

各ライブラリファイルの末尾には、次の形の説明ブロックが必要:
    # ===== タイトル =====
    # 説明や使い方（# で始まる行が続く）
"""

import json
import py_compile
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "python"
README = ROOT / "README.md"
SNIPPETS = ROOT / ".vscode" / "atcoder.code-snippets"
START = "<!-- LIBRARY-INDEX:START -->"
END = "<!-- LIBRARY-INDEX:END -->"

CATEGORIES = {
    ".": "提出用テンプレート",
    "data_structure": "データ構造",
    "graph": "グラフ",
    "math": "数学",
    "dp": "動的計画法 (DP)",
    "search": "探索",
    "array": "配列・区間",
    "strings": "文字列",
    "misc": "その他",
}

HEADER = re.compile(r"^# ===== (.+?) =====\s*$")


def parse_doc(path):
    lines = path.read_text(encoding="utf-8").rstrip("\n").split("\n")
    for i in range(len(lines) - 1, -1, -1):
        m = HEADER.match(lines[i])
        if m:
            rest = [line for line in lines[i + 1:] if line.strip()]
            if not all(line.startswith("#") for line in rest):
                break
            desc = [line[1:].strip() for line in rest]
            return m.group(1).strip(), desc
    raise SystemExit(f"{path.relative_to(ROOT)}: 末尾に '# ===== タイトル =====' から始まる説明ブロックがありません")


def collect():
    entries = []
    for path in sorted(LIB.rglob("*.py")):
        if "__pycache__" in path.parts:
            continue
        try:
            py_compile.compile(str(path), doraise=True, cfile=str(ROOT / ".build_tmp.pyc"))
        except py_compile.PyCompileError as e:
            raise SystemExit(f"{path.relative_to(ROOT)}: 構文エラー\n{e.msg}")
        title, desc = parse_doc(path)
        rel = path.relative_to(LIB)
        category = rel.parts[0] if len(rel.parts) > 1 else "."
        entries.append({
            "path": path,
            "rel": path.relative_to(ROOT).as_posix(),
            "category": category,
            "title": title,
            "desc": desc,
            "prefix": path.stem.lower(),
        })
    tmp = ROOT / ".build_tmp.pyc"
    if tmp.exists():
        tmp.unlink()
    seen = {}
    for e in entries:
        if e["prefix"] in seen:
            raise SystemExit(f"ファイル名が重複しています: {seen[e['prefix']]} と {e['rel']}")
        seen[e["prefix"]] = e["rel"]
    order = list(CATEGORIES)
    entries.sort(key=lambda e: (order.index(e["category"]) if e["category"] in order else len(order), e["category"], e["path"].stem.lower()))
    return entries


def render_readme(entries, text):
    out = [START, "", f"現在 **{len(entries)} 個** のファイルがあります（この一覧は GitHub Actions が自動で更新します）。", ""]
    current = None
    for e in entries:
        if e["category"] != current:
            current = e["category"]
            name = CATEGORIES.get(current, current)
            folder = "python/" if current == "." else f"python/{current}/"
            out += ["", f"### {name}　`{folder}`", "", "| ファイル | 内容 | スニペット |", "| --- | --- | --- |"]
        out.append(f"| [{e['path'].name}]({e['rel']}) | {e['title']} | `{e['prefix']}` |")
    out += ["", END]
    block = "\n".join(out)
    if START in text and END in text:
        head, rest = text.split(START, 1)
        tail = rest.split(END, 1)[1]
        return head + block + tail
    return text.rstrip("\n") + "\n\n" + block + "\n"


def render_snippets(entries):
    data = {}
    for e in entries:
        body = e["path"].read_text(encoding="utf-8").rstrip("\n").split("\n")
        body = [line.replace("\\", "\\\\").replace("$", "\\$") for line in body]
        data[f"{e['path'].stem}: {e['title']}"] = {
            "scope": "python",
            "prefix": e["prefix"],
            "description": e["title"],
            "body": body,
        }
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def main():
    check = "--check" in sys.argv
    entries = collect()
    targets = [
        (README, render_readme(entries, README.read_text(encoding="utf-8") if README.exists() else "")),
        (SNIPPETS, render_snippets(entries)),
    ]
    stale = []
    for path, content in targets:
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old != content:
            stale.append(path.relative_to(ROOT).as_posix())
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        print("生成ファイルが古いです。python tools/build.py を実行してください: " + ", ".join(stale))
        sys.exit(1)
    print(f"{len(entries)} ファイルを処理しました。" + (f" 更新: {', '.join(stale)}" if stale else " 変更なし"))


if __name__ == "__main__":
    main()
