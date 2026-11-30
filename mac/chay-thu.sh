#!/bin/bash
# Chạy Agent Co. trong cửa sổ Terminal (để thử, không chạy nền). Bản chạy nền: bash mac/cai-dat-chay-nen.sh
cd "$(dirname "$0")/.."
[ -x "$HOME/.agentco-venv/bin/python" ] && export PATH="$HOME/.agentco-venv/bin:$PATH"
( sleep 2; open http://localhost:4317 ) &
node app/server.js
