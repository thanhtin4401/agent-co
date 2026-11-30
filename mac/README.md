# Chạy Agent Co. 24/7 trên máy Mac ở nhà, nối Gmail và Drive cá nhân

Hướng dẫn từ đầu đến cuối: biến một máy Mac ở nhà thành "văn phòng" chạy Minh và các nhân viên suốt ngày đêm, mở được từ điện thoại ở bất cứ đâu, và cho agent đọc Gmail, Google Drive của **tài khoản Google cá nhân**. Tài khoản đó tách hẳn khỏi tài khoản Claude bạn dùng để chạy agent.

Viết ngày 2026-11-30. Thời gian làm lần đầu: khoảng 1,5 đến 2 giờ.

```
 Điện thoại / máy công ty ──(Tailscale, mạng riêng mã hoá)──► Máy Mac ở nhà (bật 24/7)
                                                               ├─ Agent Co. (app/server.js, cổng 4317)
                                                               │    └─ Claude Code ── đăng nhập TÀI KHOẢN CLAUDE (A)
                                                               └─ MCP Google (cổng 8000)
                                                                    └─ đăng nhập TÀI KHOẢN GOOGLE CÁ NHÂN (B): Gmail, Drive
```

Hai tài khoản không dính nhau: Claude dùng A để tính lượt dùng; Gmail, Drive dùng B qua một "cổng" riêng (MCP) chạy trên chính máy Mac. Đổi hay thu hồi B không ảnh hưởng A, và ngược lại.

---

## Mục lục
1. [Chuẩn bị máy Mac](#1-chuẩn-bị-máy-mac)
2. [Cài công cụ](#2-cài-công-cụ)
3. [Đưa Agent Co. sang Mac](#3-đưa-agent-co-sang-mac)
4. [Chạy nền 24/7](#4-chạy-nền-247)
5. [Mở từ điện thoại ở bất cứ đâu](#5-mở-từ-điện-thoại-ở-bất-cứ-đâu)
6. [Nối Gmail và Drive cá nhân](#6-nối-gmail-và-drive-cá-nhân-tài-khoản-google-khác-tài-khoản-claude)
7. [Vận hành hằng ngày](#7-vận-hành-hằng-ngày)
8. [Xử lý sự cố](#8-xử-lý-sự-cố)
9. [Checklist an toàn](#9-checklist-an-toàn)

---

## 1. Chuẩn bị máy Mac

**Máy nào hợp:** Mac mini là tốt nhất (ít điện, không pin, không màn hình). MacBook cũng được nhưng phải cắm sạc thường trực; pin chai nhanh hơn khi sạc 100% liên tục.

**1.1. Tài khoản người dùng riêng (nên làm).** System Settings → Users & Groups → Add User. Ví dụ tên `agentco`. Mọi thứ bên dưới cài trong tài khoản này, tách khỏi dữ liệu cá nhân khác trên máy.

**1.2. Tự đăng nhập khi khởi động.** App chạy nền theo kiểu "LaunchAgent", chỉ chạy khi tài khoản đã đăng nhập. Mất điện hay cập nhật macOS xong máy tự khởi động lại, nên cần tự đăng nhập để app tự chạy lại:
- System Settings → Users & Groups → **Automatically log in as** → chọn tài khoản ở 1.1.
- Nếu ô này mờ: FileVault (mã hoá ổ đĩa) đang bật. Bạn chọn một trong hai:
  - Giữ FileVault (an toàn hơn nếu máy bị trộm): sau mỗi lần khởi động lại phải nhập mật khẩu tại máy, app mới chạy.
  - Tắt FileVault (System Settings → Privacy & Security → FileVault): app tự chạy lại, nhưng ai lấy được máy đọc được ổ đĩa.

**1.3. Không cho máy ngủ.** System Settings → Energy (Mac mini) hoặc Battery → Options (MacBook):
- Bật **Prevent automatic sleeping when the display is off** (tên có thể hơi khác tuỳ bản macOS).
- Bật **Wake for network access**.
- Bật **Start up automatically after a power failure** (Mac mini).

Hoặc làm một lần trong Terminal (nhập mật khẩu máy khi được hỏi):

```bash
sudo pmset -a sleep 0 disksleep 0 womp 1 autorestart 1
pmset -g    # kiểm tra: sleep 0, autorestart 1
```

Màn hình vẫn được tắt (displaysleep), chỉ máy là không ngủ.

**1.4. Cập nhật macOS.** Cập nhật hết một lần trước khi cài. Về sau để tự cập nhật cũng được: máy khởi động lại xong sẽ tự đăng nhập (1.2) và app tự chạy lại (mục 4).

---

## 2. Cài công cụ

Mở **Terminal** (Spotlight: gõ "Terminal").

**2.1. Homebrew** (trình cài phần mềm cho Mac):

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Cuối quá trình, Homebrew in ra 2 dòng `echo ... >> ~/.zprofile` và `eval ...`: chép và chạy đúng 2 dòng đó, rồi đóng mở lại Terminal.

**2.2. Node.js, Git, Python, uv:**

```bash
brew install node git python uv
node -v && git --version && python3 --version && uvx --version
```

- `node`: chạy app Agent Co.
- `python3`: công cụ Excel/Word của agent (script ở mục 4 tự tạo môi trường riêng và cài `openpyxl`, `python-docx`).
- `uv`: chạy MCP Google ở mục 6.

**2.3. Claude Code** (các agent chạy qua công cụ này):

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Hoặc qua npm: `npm install -g @anthropic-ai/claude-code`. Sau đó:

```bash
claude --version
claude          # lần đầu: chọn đăng nhập bằng tài khoản Claude (gói Pro/Max) = tài khoản A
```

Trình duyệt mở ra để đăng nhập. Xong thì gõ `/exit`. Thử một câu:

```bash
claude -p "chào bạn, trả lời một câu"
```

Có câu trả lời là Claude Code đã chạy được bằng tài khoản A.

---

## 3. Đưa Agent Co. sang Mac

**3.1. Lấy code.** Repo `agent-co` của bạn trên GitHub đang để riêng tư nên cần đăng nhập GitHub:

```bash
brew install gh
gh auth login          # chọn GitHub.com → HTTPS → đăng nhập bằng trình duyệt
mkdir -p ~/Documents && cd ~/Documents
gh repo clone thanhtin4401/agent-co Agentcompany
cd Agentcompany
git checkout feat/cong-viec-office-usage   # nhánh đang dùng (hoặc main sau khi bạn merge)
```

**3.2. Mang theo dữ liệu không nằm trong git.** Các thư mục sau bị `.gitignore` chặn nên không có trong bản clone. Chép từ máy Windows sang (qua USB, Google Drive, AirDrop từ điện thoại...) vào **đúng chỗ** trong thư mục `Agentcompany` trên Mac:

| Thư mục / file | Có gì | Bỏ qua thì sao |
|---|---|---|
| `data/` | việc đã giao, lịch định kỳ, thông báo, giá vàng đã lưu, lượt dùng | bắt đầu trắng, không mất agent |
| `agents/*/chat.json` | lịch sử chat từng agent | mất lịch sử chat cũ |
| `agents/*/chat-files/` | tệp bạn từng gửi trong chat | mất tệp đính kèm cũ |

Agent, bộ não, sổ nhắc, thói quen, lộ trình học đều đã nằm trong git, không cần chép tay (miễn là bạn đã commit và push trên máy Windows).

**Trên Windows, tắt app trước khi chép** để file không bị ghi dở. Sau khi Mac chạy ổn, **chỉ để một máy chạy** (hai máy cùng chạy sẽ nhắc trùng và tốn lượt Claude gấp đôi).

**3.3. Chạy thử:**

```bash
bash mac/chay-thu.sh
```

Trình duyệt mở `http://localhost:4317`. Kiểm tra: góc trên hiện "Claude · Đã kết nối", thấy văn phòng và các nhân viên. Nhắn Minh một câu để chắc chắn agent trả lời được. Xong bấm `Ctrl + C` trong Terminal để tắt.

Ghi chú về Mac:
- Thông báo góc màn hình (Minh nhắc giờ, tự ghé) dùng thông báo của macOS. Lần đầu, macOS có thể hỏi quyền cho "Script Editor" hoặc "osascript": chọn **Allow**. Nếu không thấy thông báo, vào System Settings → Notifications → Script Editor → bật Allow Notifications.
- File `start.cmd` chỉ dành cho Windows, trên Mac dùng các script trong thư mục `mac/`.

---

## 4. Chạy nền 24/7

```bash
cd ~/Documents/Agentcompany
bash mac/cai-dat-chay-nen.sh
```

Script này:
- Tạo môi trường Python riêng `~/.agentco-venv` cho công cụ Excel/Word.
- Tạo file `~/Library/LaunchAgents/com.agentco.server.plist` để macOS tự bật app khi đăng nhập, và **tự chạy lại nếu app bị tắt hay lỗi**.
- Ghi log vào `data/server.log`.

Kiểm tra:

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://localhost:4317/api/state   # 200 là đang chạy
tail -f data/server.log                                                   # Ctrl + C để thoát
```

Các lệnh hay dùng:

| Việc | Lệnh |
|---|---|
| Khởi động lại (sau khi cập nhật code) | `launchctl kickstart -k gui/$(id -u)/com.agentco.server` |
| Tắt hẳn | `launchctl bootout gui/$(id -u)/com.agentco.server` |
| Bật lại sau khi tắt hẳn | `bash mac/cai-dat-chay-nen.sh` |
| Xem trạng thái | `launchctl print gui/$(id -u)/com.agentco.server \| head -20` |

Thử độ bền: khởi động lại máy Mac, không làm gì, chờ 1 phút rồi mở `http://localhost:4317`. App phải tự chạy.

---

## 5. Mở từ điện thoại ở bất cứ đâu

App chỉ nghe trên `127.0.0.1` (chính máy Mac), người ngoài không vào được. Để chính bạn vào từ xa, dùng **Tailscale**: một mạng riêng mã hoá chỉ gồm thiết bị của bạn, miễn phí cho cá nhân.

**Không bao giờ mở cổng 4317 trên router (port forwarding).** Agent có quyền đọc, ghi file và gọi Gmail; lộ ra internet là ai cũng điều khiển được.

**5.1. Cài Tailscale trên Mac:** tải tại https://tailscale.com/download (hoặc `brew install --cask tailscale`), mở app, đăng nhập (Google, Apple hay GitHub đều được; tài khoản này chỉ để quản lý mạng riêng).

**5.2. Cài Tailscale trên điện thoại** (App Store / Google Play), đăng nhập **cùng tài khoản Tailscale**, bật VPN.

**5.3. Mở app qua Tailscale.** Trên Mac, trong Terminal:

```bash
tailscale serve --bg 4317
```

- Nếu báo không có lệnh `tailscale`: trong app Tailscale trên Mac, vào Settings và bật cài CLI, hoặc dùng đường dẫn đầy đủ `/Applications/Tailscale.app/Contents/MacOS/Tailscale serve --bg 4317`.
- Nếu được hỏi bật HTTPS: làm theo đường link nó in ra (bật MagicDNS và HTTPS Certificates trong trang quản trị Tailscale).
- Lệnh in ra địa chỉ dạng `https://ten-may-mac.ten-mang.ts.net`. Mở địa chỉ này trên điện thoại (đã bật Tailscale), thêm vào màn hình chính cho tiện.
- `--bg` giữ cấu hình qua các lần khởi động lại. Xem: `tailscale serve status`. Tắt: `tailscale serve --https=443 off`.

Chỉ thiết bị đã đăng nhập Tailscale của bạn mới mở được địa chỉ này.

**Máy công ty** thường không cho cài Tailscale. Khi đó dùng điện thoại, hoặc cân nhắc Cloudflare Tunnel kèm Cloudflare Access (chỉ cho đúng email của bạn vào). Cách đó phức tạp hơn, không nằm trong hướng dẫn này.

---

## 6. Nối Gmail và Drive cá nhân (tài khoản Google khác tài khoản Claude)

**Cách hoạt động:** trên Mac chạy thêm một **MCP server** (chương trình trung gian) tên `workspace-mcp`. Nó giữ quyền truy cập Gmail, Drive của **tài khoản Google B**. Claude Code (đăng nhập tài khoản A) gọi MCP này như một công cụ. Bạn chọn nhân viên nào được dùng.

`workspace-mcp` là phần mềm mã nguồn mở của cộng đồng (https://github.com/taylorwilsdon/google_workspace_mcp), **không phải** của Google hay Anthropic. Mã truy cập Google nằm trên máy Mac của bạn, không gửi cho bên thứ ba nào ngoài Google.

> Tại sao không dùng "connector Google" trên claude.ai? Connector đó gắn với tài khoản claude.ai và chạy ở phía Claude, khó tách hẳn sang một tài khoản Google riêng cho agent chạy nền. MCP chạy trên Mac giữ mọi thứ ở nhà bạn và tách rõ hai tài khoản.

### 6.1. Tạo "chìa khoá" Google (làm 1 lần, đăng nhập bằng tài khoản B)

Làm trên trình duyệt của Mac, **đăng nhập Google bằng tài khoản B** (tài khoản cá nhân có Gmail, Drive bạn muốn nối). Giao diện Google Cloud thỉnh thoảng đổi tên mục; nếu không thấy đúng chữ, tìm mục có ý tương tự.

1. Vào https://console.cloud.google.com → chọn project ở thanh trên → **New Project** → đặt tên `agentco-ca-nhan` → Create. Không cần thẻ thanh toán cho việc này.
2. **Bật API:** menu → APIs & Services → Library → tìm và bấm **Enable** cho:
   - **Gmail API**
   - **Google Drive API**
   - (tuỳ chọn) Google Calendar API, Google Docs API, Google Sheets API nếu sau này muốn dùng.
3. **Màn hình xin quyền (OAuth consent screen / Google Auth Platform):**
   - Get started → App name: `Agent Co ca nhan`, User support email: email tài khoản B.
   - Audience: **External**.
   - Contact email: email B → đồng ý điều khoản → Create.
   - Mục **Audience → Test users** → Add users → thêm chính email B.
4. **Tạo OAuth client:** mục **Clients** (hoặc APIs & Services → Credentials → Create credentials → OAuth client ID):
   - Application type: **Desktop app**, tên `agentco-mac` → Create.
   - Bấm **Download JSON**.
5. Lưu file JSON vào đúng chỗ (ngoài thư mục Agentcompany, để không lỡ đưa lên GitHub):

```bash
mkdir -p ~/.config/workspace-mcp
mv ~/Downloads/client_secret_*.json ~/.config/workspace-mcp/client_secret.json
chmod 600 ~/.config/workspace-mcp/client_secret.json
```

6. **Tránh phải đăng nhập lại mỗi 7 ngày:** khi app ở trạng thái **Testing**, Google cho quyền hết hạn sau 7 ngày. Vào **Audience** → **Publish app** → chuyển sang **In production**. Vì app chưa được Google xét duyệt, lúc đăng nhập (6.3) sẽ hiện cảnh báo "Google hasn't verified this app": bấm **Advanced** → **Go to Agent Co ca nhan (unsafe)**. Cảnh báo này bình thường với app tự làm cho riêng mình. Nếu đã đăng nhập khi còn Testing, đăng nhập lại một lần sau khi chuyển.

### 6.2. Chạy MCP Google nền 24/7

```bash
cd ~/Documents/Agentcompany
GMAIL=ten.ban@gmail.com bash mac/cai-dat-google-mcp.sh
```

(thay bằng địa chỉ Gmail của tài khoản B; bỏ phần `GMAIL=...` cũng được)

Script này:
- Chạy `workspace-mcp` chỉ với **Gmail và Drive**, ở **chế độ chỉ đọc** (`--read-only`): agent đọc, tìm thư và file, không gửi thư, không xoá, không sửa.
- Chỉ nghe trên `127.0.0.1:8000` (chính máy Mac).
- Tự bật khi đăng nhập, tự chạy lại nếu lỗi. Log ở `~/Library/Logs/agentco-google-mcp.log`.
- Đăng ký MCP với Claude Code: `claude mcp add --scope user --transport http workspace-mcp http://localhost:8000/mcp`.

Muốn agent được **gửi thư, tạo file**: chạy lại với `--full`. Chỉ làm khi đã quen, và xem 6.4.

Kiểm tra:

```bash
claude mcp list            # thấy "workspace-mcp ... Connected" là được
tail -20 ~/Library/Logs/agentco-google-mcp.log
uvx workspace-mcp --help   # xem đủ các cờ của bản đang cài (tên cờ có thể đổi giữa các phiên bản)
```

### 6.3. Đăng nhập tài khoản Google B (1 lần) và cấp cho nhân viên

**Đăng nhập:** làm **ngay trên máy Mac** (hoặc qua Screen Sharing), vì Google trả kết quả về `localhost` của máy Mac.

```bash
cd ~/Documents/Agentcompany
claude
```

Trong Claude Code gõ: `Dùng workspace-mcp liệt kê 5 email mới nhất trong hộp thư của tôi`. Lần đầu, MCP trả về một đường link đăng nhập Google (hoặc tự mở trình duyệt). Mở link, **chọn tài khoản B**, đồng ý quyền. Quay lại Terminal, hỏi lại câu trên: thấy danh sách email là xong. Gõ `/exit`.

Kể từ đây mã truy cập được lưu trên Mac; agent chạy nền dùng lại, không cần đăng nhập nữa (trừ khi bạn thu hồi quyền hay đổi mật khẩu Google).

**Cấp cho nhân viên:** trong app Agent Co., bấm nút **KẾT NỐI** (quản lý MCP) → bấm "Kiểm tra lại" → thấy `workspace-mcp` → tick các nhân viên được dùng. App ghi dòng `mcp: workspace-mcp` vào `agents/<id>/AGENT.md` của họ.

Gợi ý cấp:
| Nhân viên | Dùng để |
|---|---|
| Minh (`dieu-phoi`) | bản tin sáng: thư quan trọng chưa đọc, lịch hẹn trong thư |
| Ngân (`tai-chinh`) | đọc thư hoá đơn, sao kê, biên lai để ghi chi tiêu |
| Khoa (`hoc-tap`) | tìm tài liệu học trong Drive |

Thử: nhắn Ngân "Tìm các email hoá đơn tháng này trong Gmail và tổng hợp số tiền".

### 6.4. An toàn với Gmail, Drive

- **Bắt đầu bằng chỉ đọc.** Agent trong app chạy tự động, không hỏi lại từng lần dùng công cụ. Ở chế độ `--full`, agent có thể gửi thư thật.
- Khi cần gửi thư: để agent **soạn nháp** trong chat, bạn tự gửi. Chỉ bật `--full` khi thật sự cần, và chỉ cấp cho nhân viên cần.
- **Thu hồi ngay khi nghi ngờ:** vào https://myaccount.google.com/permissions bằng tài khoản B → chọn "Agent Co ca nhan" → Remove access. Hoặc tắt MCP: `launchctl bootout gui/$(id -u)/com.agentco.google-mcp`.
- Không bao giờ chép `client_secret.json` vào thư mục Agentcompany hay đưa lên GitHub.

---

## 7. Vận hành hằng ngày

**Cập nhật code mới** (sau khi sửa trên máy khác và đã push):

```bash
cd ~/Documents/Agentcompany
git pull
launchctl kickstart -k gui/$(id -u)/com.agentco.server
```

Chỉ sửa giao diện (`app/public/index.html`) thì không cần khởi động lại, tải lại trang là đủ. Sửa `app/server.js` thì phải khởi động lại.

**Sao lưu:**
- Bật **Time Machine** với một ổ cứng ngoài (System Settings → General → Time Machine). Sao lưu cả `data/` và lịch sử chat.
- Định kỳ commit và push phần agent, bộ não lên GitHub (repo riêng tư).

**Lượt dùng Claude:** Minh tự ghé 3 lần mỗi ngày, các việc định kỳ cũng chạy tự động, tất cả tính vào gói Claude của tài khoản A. Theo dõi ô "Phiên 5 giờ" và "Giới hạn tuần" trên app. Thấy gần chạm trần thì bớt lịch tự chạy.

**Đăng nhập Claude hết hạn:** app hiện cảnh báo đỏ. Mở Terminal trên Mac (hoặc Screen Sharing), chạy `claude`, đăng nhập lại.

**Truy cập màn hình Mac từ xa** (khi cần đăng nhập lại cái gì đó): System Settings → General → Sharing → bật **Screen Sharing**. Từ Mac khác dùng Finder → Network, hoặc từ iPhone dùng app VNC; đi qua địa chỉ Tailscale của máy.

---

## 8. Xử lý sự cố

| Triệu chứng | Kiểm tra | Cách sửa |
|---|---|---|
| Không mở được `localhost:4317` | `tail -50 data/server.log` | chạy lại `bash mac/cai-dat-chay-nen.sh`; lỗi `EADDRINUSE` nghĩa là đang có app khác dùng cổng 4317 (tắt `chay-thu.sh` nếu còn mở) |
| App báo "Không tìm thấy Claude Code CLI" | `which claude` | cài lại mục 2.3, rồi chạy lại `bash mac/cai-dat-chay-nen.sh` (script ghi đường dẫn claude vào cấu hình) |
| Agent không trả lời, báo lỗi đăng nhập | chạy `claude -p "test"` trong Terminal | đăng nhập lại: `claude` |
| Agent làm Excel/Word bị lỗi `python` | `~/.agentco-venv/bin/python -c "import openpyxl, docx"` | xoá `~/.agentco-venv` rồi chạy lại `bash mac/cai-dat-chay-nen.sh` |
| `workspace-mcp` không "Connected" | `tail -50 ~/Library/Logs/agentco-google-mcp.log` | kiểm tra file `client_secret.json`; chạy lại `bash mac/cai-dat-google-mcp.sh` |
| Gmail báo "token expired / revoked" | trạng thái app Google còn Testing? | làm 6.1 bước 6 (Publish app), rồi đăng nhập lại 6.3 |
| Không thấy thông báo góc màn hình | System Settings → Notifications | bật thông báo cho Script Editor; thông báo chỉ hiện trên chính máy Mac |
| Điện thoại không mở được địa chỉ `.ts.net` | Tailscale trên điện thoại đã bật chưa | bật VPN Tailscale; trên Mac chạy `tailscale serve status` |
| Sau mất điện app không chạy | máy có tự đăng nhập không | xem 1.2 (tự đăng nhập, FileVault) và 1.3 (autorestart) |

---

## 9. Checklist an toàn

- [ ] Không mở cổng 4317 hay 8000 trên router; chỉ vào từ xa qua Tailscale.
- [ ] Tài khoản Tailscale có bật xác thực 2 lớp.
- [ ] Tài khoản Google B có bật xác thực 2 lớp.
- [ ] MCP Google đang ở chế độ chỉ đọc (trừ khi bạn chủ động bật `--full`).
- [ ] `client_secret.json` nằm ở `~/.config/workspace-mcp/`, không nằm trong repo.
- [ ] Repo GitHub `agent-co` để **Private** (repo có thông tin cá nhân: thói quen, tài chính, lộ trình học).
- [ ] Máy Mac có mật khẩu đăng nhập; cân nhắc FileVault (xem 1.2).
- [ ] Chỉ một máy chạy Agent Co. cùng lúc.

---

Nguồn tham khảo:
- workspace-mcp (MCP Google Workspace mã nguồn mở): https://github.com/taylorwilsdon/google_workspace_mcp , https://pypi.org/project/workspace-mcp/
- Hướng dẫn chính thức của Google về MCP cho Workspace: https://developers.google.com/workspace/guides/configure-mcp-servers
- Google Cloud: quyền của app ở trạng thái Testing hết hạn sau 7 ngày: https://support.google.com/cloud/answer/10311615
