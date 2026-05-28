<!-- markdownlint-disable MD012 MD013 MD033 MD036 MD040 MD041 MD060 -->

<div align="center">
  <a href="HTTPS://t.me/alonekingstarback">
    <img src="https://iili.io/FLRJNMG.th.png" alt="hemanth Logo" width="140" />
  </a>

# hemanth (@alonekingstarback)

**A Multi Functional Telegram bot to download from anywhere — torrents, Mega, YouTube, Google Drive, rclone, etc — and upload to Telegram, Cloud Drives, DDLs, or any rclone remote. Built-in FFmpeg processing, archive handling, torrent search, RSS monitoring, and web UI for file selection.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![MongoDB](https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white)](https://www.mongodb.com/)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-2ea043.svg)](LICENSE)
[![Telegram](https://img.shields.io/badge/Telegram-Channel-2ea043?logo=telegram&labelColor=161b22)](HTTPS://t.me/alonekingstarback)

[Channel](HTTPS://t.me/alonekingstarback) · [Support](HTTPS://t.me/alonekingstarback) · [Owner](HTTPS://t.me/alonekingstarback)

</div>

---

## 📚 Table of Contents

- [✨ Why hemanth](#-why-hemanth)
- [🚀 Highlights](#-highlights)
- [⚡ Quick Start](#-quick-start)
- [💬 Commands](#-commands)
- [🎬 Media Features](#-media-features)
- [🧭 Deployment Notes](#-deployment-notes)
- [🙏 Credits](#-credits)
- [📄 License](#-license)

---

## ✨ Why hemanth

hemanth is built for efficiency. It combines classic mirroring workflows with advanced media tools like compression, track selection, and smart metadata management.

- 🔌 **Versatile Sources:** Magnets, Torrents, Direct Links, Mega, GDrive, YT-DLP, Telegram, Rclone.
- 🎯 **Flexible Uploads:** Telegram (Leech), GDrive, Rclone, GoFile, BuzzHeavier, PixelDrain.
- 🎬 **Advanced Media Tools:** Video Compression (144p to 4K), RMStream (Track/Subtitle selector), Video Merging.
- 🗜️ **Archive handling:** Auto-extract, zip, password support.
- 🛡️ **Strong Controls:** Per-user settings, task limits, queues, and MongoDB persistence.

---

## 🚀 Highlights

### 🎬 Powerful Media Processing
- **Compress Video:** Compress any video to 144p, 240p, 360p, 480p, 720p, 1080p, 2160p or 4K.
- **RMStream:** Interactive selection of audio tracks and subtitles to keep or remove.
- **Merge Videos:** Merge multiple videos into one, with optional auto-extraction from archives.
- **Metadata:** Apply global metadata (links/text) to all media tracks automatically.

---

## ⚡ Quick Start

```bash
git clone HTTPS://t.me/alonekingstarback.git
cd hemanth
cp sample_config.py config.py
# Edit config.py
docker compose up -d --build
```

---

## 💬 Commands

### 📥 Download & Upload
- `/mirror <link>` - Download and upload to Cloud/Rclone.
- `/leech <link>` - Download and upload to Telegram.
- `/ytdl <link>` - Download from YouTube/Social Media.
- `/uphoster <link>` - Upload to DDL servers.

### 🎬 Specialized Media Commands
- `/merge <link> -e` - Extract archives and merge all videos inside into one.
- `/compress <link>` - Compress video (Bot will ask for quality).
- `/rmstream <link>` - Remove unwanted audio/subtitle tracks via inline buttons.

### 🧩 Arguments
- `-n <new name>` - Rename file.
- `-e` - Extract archives.
- `-z` - Zip files.
- `-mv` - Merge videos.
- `-cp <quality>` - Compress to specific quality (e.g., `-cp 720p`).
- `-rs` - Trigger RMStream selection.

---

## 🎬 Media Features

### 📉 Compression
Enable in `/usetting` to automatically compress all incoming tasks, or use `/compress` for individual files. Supports HEVC (x265) for high quality at low file sizes.

### ✂️ RMStream
Tired of multi-audio files taking up space? Use RMStream to pick exactly which audio and subtitle tracks you want to keep. The bot provides easy-to-use inline buttons for selection.

### 🔗 Metadata
Set your metadata value (e.g., `HTTPS://t.me/alonekingstarback`) in FF Media Settings. The bot will automatically tag all your media files with this value in titles and stream tags.

---

## 🙏 Credits

- **Owner:** [Hemanth](HTTPS://t.me/alonekingstarback)
- **Base Bot:** hemanth Ecosystem
- **Inspiration:** Encoding-Bot, TG-AudioSelector

---

## 📄 License

[GNU Affero General Public License v3.0](LICENSE)

<div align="center">
  <em>Made with ❤️ by <a href="HTTPS://t.me/alonekingstarback">Hemanth</a></em>
</div>
