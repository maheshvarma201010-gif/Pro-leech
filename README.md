# hemanth-WZML

**A Multi Functional Telegram bot to download from anywhere — torrents, Mega, YouTube, Google Drive, rclone, etc — and upload to Telegram, Cloud Drives, DDLs, or any rclone remote. Built-in FFmpeg processing, archive handling, torrent search, RSS monitoring, and web UI for file selection. Based on hemanth-WZML**

## 👤 Owner
- **Name**: hemanth
- **Username**: @alonekingstarback
- **Telegram**: [HTTPS://t.me/alonekingstarback](HTTPS://t.me/alonekingstarback)

---

## 🚀 Key Features

### 🎬 Advanced Media Tools
- **Merge**: Use `/merge link -e` to extract and merge video parts into a single MKV file automatically.
- **Compress**: Use `/compress link` to transcode videos to various qualities (144p to 4k) using efficient x265 encoding.
- **RmStream**: Remove unwanted audio tracks and subtitles via an interactive selection menu. Use `/rmstream link`.
- **Metadata**: Unified metadata setting in User Settings. Set once (e.g., `https://t.me/alonekingstarback`) to apply to all media titles and streams.

### 🌐 Universal Download & Upload
- **Download Engines**: Aria2c, qBittorrent, MegaSDK, Google Drive, yt-dlp, Telegram, rclone, JDownloader.
- **Upload Targets**: Telegram (Leech), Google Drive, rclone remotes, GoFile, BuzzHeavier, PixelDrain.

---

## 🛠 Installation

### 🐳 Docker (Recommended)
1. Clone the repo:
   ```bash
   git clone HTTPS://t.me/alonekingstarback
   cd hemanth-WZML
   ```
2. Configure `config.py` with your `BOT_TOKEN`, `OWNER_ID`, etc.
3. Build and run:
   ```bash
   docker compose up -d --build
   ```

---

## 💬 Command Usage

| Command | Usage Example |
|---------|---------------|
| `/mirror` | `/mirror https://example.com/file.zip` |
| `/leech` | `/leech link -up @alonekingstarback` |
| `/merge` | `/merge link1 link2 -n FinalMovie` |
| `/compress`| `/compress video_link` (Select quality from menu) |
| `/rmstream`| `/rmstream video_link` (Select tracks to remove) |

---

## 🤝 Credits
- **hemanth** (@alonekingstarback)
- hemanth-WZML Community

