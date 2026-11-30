#!/bin/bash
# Chạy MCP Google Workspace (Gmail, Drive) nền 24/7 trên Mac, dùng tài khoản Google CÁ NHÂN của bạn,
# tách khỏi tài khoản Claude. Đọc mục 6 của mac/README.md trước khi chạy.
#   bash mac/cai-dat-google-mcp.sh            # chỉ đọc (mặc định, an toàn)
#   bash mac/cai-dat-google-mcp.sh --full     # cho phép cả thao tác ghi (gửi thư, sửa file...)
#   GMAIL=ten.ban@gmail.com bash mac/cai-dat-google-mcp.sh   # ghi sẵn địa chỉ Gmail cá nhân cho MCP
# Gỡ:   launchctl bootout gui/$(id -u)/com.agentco.google-mcp && rm ~/Library/LaunchAgents/com.agentco.google-mcp.plist
set -euo pipefail

LABEL="com.agentco.google-mcp"
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
SECRET="$HOME/.config/workspace-mcp/client_secret.json"
LOG="$HOME/Library/Logs/agentco-google-mcp.log"
PORT=8000

UVX="$(command -v uvx || true)"
[ -n "$UVX" ] || { echo "Chưa có uv. Cài bằng: brew install uv"; exit 1; }
[ -f "$SECRET" ] || { echo "Chưa thấy $SECRET. Làm mục 6.1 (tạo OAuth client, tải file JSON) trước."; exit 1; }
chmod 600 "$SECRET"

ARGS="<string>workspace-mcp</string><string>--transport</string><string>streamable-http</string><string>--tools</string><string>gmail</string><string>drive</string>"
if [ "${1:-}" != "--full" ]; then
  ARGS="$ARGS<string>--read-only</string>"
  echo "Chế độ CHỈ ĐỌC: agent đọc được thư và file, không gửi thư hay sửa file."
fi

# địa chỉ Gmail cá nhân (tuỳ chọn): GMAIL=ten.ban@gmail.com bash mac/cai-dat-google-mcp.sh
EMAIL_KEY=""
if [ -n "${GMAIL:-}" ]; then EMAIL_KEY="
    <key>USER_GOOGLE_EMAIL</key><string>$GMAIL</string>"; fi

BREW_PREFIX="$(brew --prefix 2>/dev/null || echo /opt/homebrew)"
mkdir -p "$HOME/Library/LaunchAgents" "$(dirname "$LOG")"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key>
  <array><string>$UVX</string>$ARGS</array>
  <key>EnvironmentVariables</key>
  <dict>
    <key>PATH</key><string>$BREW_PREFIX/bin:$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin</string>
    <key>GOOGLE_CLIENT_SECRET_PATH</key><string>$SECRET</string>
    <key>WORKSPACE_MCP_HOST</key><string>127.0.0.1</string>
    <key>WORKSPACE_MCP_PORT</key><string>$PORT</string>$EMAIL_KEY
  </dict>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>ThrottleInterval</key><integer>10</integer>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict>
</plist>
EOF

launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
launchctl kickstart -k "gui/$(id -u)/$LABEL"

# đăng ký với Claude Code (một lần, cho mọi thư mục)
if command -v claude >/dev/null 2>&1; then
  claude mcp remove --scope user workspace-mcp >/dev/null 2>&1 || true
  claude mcp add --scope user --transport http workspace-mcp "http://localhost:$PORT/mcp"
fi

echo ""
echo "Xong. MCP Google chạy nền ở http://localhost:$PORT/mcp"
echo "Xem log: tail -f \"$LOG\""
echo "Bước tiếp: làm mục 6.3 trong mac/README.md để đăng nhập tài khoản Google cá nhân và cấp cho nhân viên."
