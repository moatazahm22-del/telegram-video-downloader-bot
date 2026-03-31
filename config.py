import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

# Base Directory
BASE_DIR = Path(__file__).resolve().parent

# Bot Configuration
BOT_TOKEN = os.getenv('BOT_TOKEN', '').strip()
ADMIN_ID = int(os.getenv('ADMIN_ID', '0') or 0)

# Database Configuration
DB_DIR = BASE_DIR / 'database'
DB_DIR.mkdir(exist_ok=True)
DB_PATH = os.getenv('DB_PATH', str(DB_DIR / 'bot.db'))

# Logging Configuration
LOG_DIR = BASE_DIR / 'logs'
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = str(LOG_DIR / 'bot.log')

# Downloads Configuration
DOWNLOAD_DIR = BASE_DIR / 'downloads'
DOWNLOAD_DIR.mkdir(exist_ok=True)

# Media Constraints
MAX_SEND_SIZE_MB = int(os.getenv('MAX_SEND_SIZE_MB', '45'))
MAX_SEND_SIZE = MAX_SEND_SIZE_MB * 1024 * 1024

# Supported Domains for yt-dlp
SUPPORTED_DOMAINS = (
    'facebook.com', 'fb.watch', 'tiktok.com', 
    'instagram.com', 'instagr.am', 'reels.instagram.com',
    'youtube.com', 'youtu.be', 'twitter.com', 'x.com'
)

# Timeout for downloads (seconds)
DOWNLOAD_TIMEOUT = int(os.getenv('DOWNLOAD_TIMEOUT', '300'))
