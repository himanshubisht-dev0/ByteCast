import re
import logging
from urllib.parse import urlparse, parse_qs
import requests
from typing import Dict, Any, Optional, Tuple
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound, VideoUnavailable

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class YouTubeService:
    def __init__(self):
        self.base_url = "https://www.youtube.com/watch"
    
    def extract_video_id(self, youtube_url: str) -> Optional[str]:
        """
        Extract YouTube video ID from a URL
        
        Args:
            youtube_url: URL of the YouTube video
            
        Returns:
            YouTube video ID or None if invalid URL
        """
        try:
            # Handle youtu.be short URLs
            if "youtu.be" in youtube_url:
                return youtube_url.split("/")[-1].split("?")[0]
            
            # Handle standard youtube.com URLs
            parsed_url = urlparse(youtube_url)
            if parsed_url.netloc in ("www.youtube.com", "youtube.com"):
                if parsed_url.path == "/watch":
                    return parse_qs(parsed_url.query)["v"][0]
                elif match := re.search(r"/embed/([^/?]+)", parsed_url.path):
                    return match.group(1)
                elif match := re.search(r"/v/([^/?]+)", parsed_url.path):
                    return match.group(1)
            
            return None
        except Exception as e:
            logger.error(f"Error extracting video ID: {str(e)}")
            return None
    
    async def get_transcript(self, video_id: str) -> Tuple[bool, Dict[str, Any]]:
        """
        Get transcript for a YouTube video using youtube-transcript-api
        
        Args:
            video_id: YouTube video ID
            
        Returns:
            Tuple containing success status and transcript data or error message
        """
        try:
            # Try to get transcript in English first, then try other languages
            transcript_list = None
            try:
                transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=['en'])
            except (TranscriptsDisabled, NoTranscriptFound):
                # Try to get any available transcript
                try:
                    transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
                except Exception as e:
                    logger.warning(f"Could not fetch transcript for video {video_id}: {str(e)}")
                    return False, {"error": "Transcripts are not available for this video. The video may not have captions enabled."}
            
            # Combine all transcript text
            transcript_text = " ".join([item["text"] for item in transcript_list])
            
            return True, {
                "video_id": video_id,
                "transcript": transcript_text,
                "language": transcript_list[0].get("language", "unknown") if transcript_list else "unknown"
            }
        except VideoUnavailable:
            logger.error(f"Video {video_id} is unavailable")
            return False, {"error": "Video is unavailable or has been removed"}
        except Exception as e:
            logger.error(f"Error fetching transcript: {str(e)}")
            return False, {"error": f"Failed to fetch transcript: {str(e)}"}
    
    async def get_video_info(self, video_id: str) -> Dict[str, Any]:
        """
        Get information about a YouTube video using oEmbed API
        
        Args:
            video_id: YouTube video ID
            
        Returns:
            Dictionary containing video information
        """
        try:
            # Use oEmbed API as it doesn't require API key
            oembed_url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={video_id}&format=json"
            response = requests.get(oembed_url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "video_id": video_id,
                    "title": data.get("title", "Unknown Title"),
                    "author": data.get("author_name", "Unknown Channel"),
                    "thumbnail_url": data.get("thumbnail_url", ""),
                    "html": data.get("html", "")
                }
            else:
                logger.warning(f"Could not fetch video info for {video_id}: HTTP {response.status_code}")
                return {
                    "video_id": video_id,
                    "title": "Unknown Title",
                    "author": "Unknown Channel",
                    "thumbnail_url": "",
                    "html": ""
                }
        except Exception as e:
            logger.error(f"Error fetching video info: {str(e)}")
            return {
                "video_id": video_id,
                "title": "Unknown Title",
                "author": "Unknown Channel",
                "thumbnail_url": "",
                "html": ""
            }
