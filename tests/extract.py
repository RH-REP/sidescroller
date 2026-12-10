#!/usr/bin/env python3
"""index.html からゲームのスクリプトを tests/g.js に取り出す（Mac・Windows どちらでも動く）。

    python3 extract.py [../index.html]     # Mac（sh extract.sh も同じことをする）
    py -3 extract.py [..\\index.html]       # Windows

読み書きは UTF-8・改行 LF に決めてある（Windows の既定の cp932 で読むと日本語で落ちる）。
node があれば、取り出した g.js の文法を node --check で確かめる。
"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def extract(src: Path, dst: Path) -> None:
    s = src.read_bytes().decode("utf-8")
    dst.write_bytes(s.split("<script>")[1].split("</script>")[0].encode("utf-8"))


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    src = Path(argv[0]) if argv else HERE.parent / "index.html"
    if not src.is_absolute():
        src = (Path.cwd() / src).resolve()
    dst = HERE / "g.js"
    extract(src, dst)
    node = shutil.which("node")
    if not node:
        print("g.js を書いた。node が見つからないので文法の確かめは飛ばした（https://nodejs.org/ から入れる）")
        return 0
    r = subprocess.run([node, "--check", str(dst)])
    if r.returncode == 0:
        print("g.js OK")
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
