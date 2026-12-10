#!/bin/sh
# 使い方: sh extract.sh ../index.html   → tests/g.js にゲームのスクリプトを取り出す
# 中身は extract.py（Windows では py -3 extract.py）。読み書きは UTF-8 に決めてある
cd "$(dirname "$0")"
python3 extract.py "${1:-../index.html}"
