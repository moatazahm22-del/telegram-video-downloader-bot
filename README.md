# 🤖 Production-Ready Telegram Video Downloader Bot

A professional, modular, and robust Telegram bot built with **aiogram** and **yt-dlp** to download videos from various social media platforms.

## 🚀 Features

- **Multi-Platform Support:** Download from Facebook, TikTok, Instagram, YouTube, Twitter (X), and more.
- **Production-Ready Structure:** Clean, modular code organized into handlers, services, and utils.
- **Safe Downloads:** Implements timeout handling and automatic cleanup of temporary files.
- **Database Integration:** SQLite for user tracking and statistics.
- **Admin Tools:** Commands for stats and broadcasting messages to all users.
- **Logging:** Rotating file logs for easy debugging and monitoring.
- **Deployment Ready:** Optimized for platforms like Railway, Render, and Heroku.

## 🛠️ Project Structure

```text
project/
├── main.py             # Entry point
├── config.py           # Configuration & Env variables
├── requirements.txt    # Dependencies
├── .env.example        # Environment template
├── .gitignore          # Git ignore rules
├── handlers/           # Bot command & message handlers
├── services/           # Core logic (downloader, sender)
├── database/           # DB connection & operations
├── utils/              # Helpers, validators, logging
├── logs/               # Bot logs (auto-generated)
└── downloads/          # Temp download folder (auto-generated)
```

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd <project-folder>
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Copy `.env.example` to `.env` and fill in your details:
```bash
cp .env.example .env
```
- `BOT_TOKEN`: Your Telegram Bot Token from [@BotFather](https://t.me/BotFather).
- `ADMIN_ID`: Your Telegram User ID from [@userinfobot](https://t.me/userinfobot).

### 4. Run the Bot
```bash
python main.py
```

## 🚢 Deployment

### Railway / Render
1. Connect your GitHub repository.
2. Add the environment variables from `.env.example` in the platform's dashboard.
3. Set the start command to: `python main.py`.
4. The bot will automatically initialize the database and start polling.

## 📝 License
This project is open-source and available under the MIT License.
