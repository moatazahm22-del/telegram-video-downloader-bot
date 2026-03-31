import os
import asyncio
import tempfile
import shutil
import logging
from pathlib import Path
import yt_dlp
from config import DOWNLOAD_DIR, DOWNLOAD_TIMEOUT

logger = logging.getLogger(__name__)

def _find_downloaded_file(temp_dir, info, ydl):
    """
    Locates the downloaded file in the temporary directory.
    """
    try:
        filepath = ydl.prepare_filename(info)
        # Check for merged file (common in yt-dlp)
        merged = os.path.splitext(filepath)[0] + '.mp4'
        if os.path.exists(merged):
            return merged
        if os.path.exists(filepath):
            return filepath
        
        # Fallback: find the largest file in the temp directory
        candidates = []
        for root, _, files in os.walk(temp_dir):
            for f in files:
                candidates.append(os.path.join(root, f))
        if candidates:
            return max(candidates, key=os.path.getsize)
    except Exception as e:
        logger.error(f"File resolution failed: {e}")
    return None

async def download_media(url):
    """
    Downloads media from a URL using yt-dlp in a thread-safe manner with timeout handling.
    """
    loop = asyncio.get_event_loop()
    temp_dir = tempfile.mkdtemp(prefix='ytdlp_', dir=str(DOWNLOAD_DIR))

    def _download():
        ydl_opts = {
            'outtmpl': os.path.join(temp_dir, '%(title).80s_%(id)s.%(ext)s'),
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'merge_output_format': 'mp4',
            'noplaylist': True,
            'quiet': True,
            'no_warnings': True,
            'restrictfilenames': True,
            'socket_timeout': 30,
            'retries': 5,
            'nocheckcertificate': True,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            try:
                info = ydl.extract_info(url, download=True)
                if isinstance(info, dict) and 'entries' in info:
                    info = next(iter(info['entries']))
                
                filepath = _find_downloaded_file(temp_dir, info, ydl)
                if not filepath:
                    raise RuntimeError('Downloaded file not found')
                
                return {
                    'title': info.get('title', 'video'),
                    'filepath': filepath,
                    'temp_dir': temp_dir,
                }
            except Exception as e:
                logger.error(f"yt-dlp download error for {url}: {e}")
                raise

    try:
        # Run the blocking download function in an executor with a timeout
        return await asyncio.wait_for(loop.run_in_executor(None, _download), timeout=DOWNLOAD_TIMEOUT)
    except asyncio.TimeoutError:
        logger.error(f"Download timed out for URL: {url}")
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise RuntimeError("Download timed out. Please try again later.")
    except Exception as e:
        logger.error(f"Error in download_media: {e}")
        shutil.rmtree(temp_dir, ignore_errors=True)
        raise

def cleanup_temp(temp_dir):
    """
    Safely removes a temporary directory.
    """
    try:
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)
            logger.info(f"Cleaned up temp directory: {temp_dir}")
    except Exception as e:
        logger.error(f"Failed to cleanup temp directory {temp_dir}: {e}")
