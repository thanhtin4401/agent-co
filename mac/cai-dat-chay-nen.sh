#!/bin/bash
# Cài Agent Co. chạy nền 24/7 trên macOS bằng launchd (tự bật khi đăng nhập, tự chạy lại nếu bị tắt).
# Chạy trong Terminal, tại thư mục Agent Co.:   bash mac/cai-dat-chay-nen.sh
# Gỡ:   launchctl bootout gui/$(id -u)/com.agentco.server && rm ~/Library/LaunchAgents/com.agentco.server.plist
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
LABEL="com.agentco.server"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
VENV="$HOME/.agentco-venv"

NODE="$(command -v node || true)"
[ -n "$NODE" ] || { echo "Chưa có Node.js. Cài bằng: brew install node"; exit 1; }
CLAUDE_BIN="$(command -v claude || true)"
[ -n "$CLAUDE_BIN" ] || { echo "Chưa có Claude Code. Cài theo mục 2 của mac/README.md rồi chạy lại."; exit 1; }

# Python riêng cho công cụ Excel/Word (tools/office.py gọi lệnh "python")
if [ ! -x "$VENV/bin/python" ]; then
  echo "Tạo môi trường Python cho công cụ Excel/Word..."
  python3 -m venv "$VENV"
  "$VENV/bin/pip" install --quiet --upgrade pip
  "$VENV/bin/pip" install --quiet openpyxl python-docx
fi

BREW_PREFIX="$(brew --prefix 2>/dev/null || echo /opt/homebrew)"
RUN_PATH="$VENV/bin:$BREW_PREFIX/bin:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"

mkdir -p "$HOME/Library/LaunchAgents" "$ROOT/data"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key>
  <array>
    <string>$NODE</string>
    <string>$ROOT/app/server.js</string>
  </array>
  <key>WorkingDirectory</key><string>$ROOT</string>
  <key>EnvironmentVariables</key>
  <dict>
    <key>PATH</key><string>$RUN_PATH</string>
    <key>CLAUDE_BIN</key><string>$CLAUDE_BIN</string>
  </dict>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>ThrottleInterval</key><integer>10</integer>
  <key>StandardOutPath</key><string>$ROOT/data/server.log</string>
  <key>StandardErrorPath</key><string>$ROOT/data/server.log</string>
</dict>
</plist>
EOF

launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
launchctl kickstart -k "gui/$(id -u)/$LABEL"

echo ""
echo "Xong. Agent Co. đang chạy nền: http://localhost:4317"
echo "Xem log:        tail -f \"$ROOT/data/server.log\""
echo "Khởi động lại:  launchctl kickstart -k gui/\$(id -u)/$LABEL"
echo "Tắt hẳn:        launchctl bootout gui/\$(id -u)/$LABEL"
