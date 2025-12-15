

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
import re
import yt_dlp
import json

class YouTubeService:
    @staticmethod
    def extract_video_id(url: str) -> str:
        """Extract video ID from YouTube URL"""
        patterns = [
            r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&\n?#]+)',
            r'youtube\.com\/embed\/([^&\n?#]+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        raise ValueError("Invalid YouTube URL")
    
    @staticmethod
    def clean_transcript(text: str) -> str:
        """Clean transcript by removing timestamps, artifacts, and formatting"""
        # Remove JSON structure artifacts if present
        try:
            # Check if it's JSON data
            if text.strip().startswith('{'):
                data = json.loads(text)
                if 'events' in data:
                    # Extract text from YouTube's JSON3 format
                    text_parts = []
                    for event in data.get('events', []):
                        if 'segs' in event:
                            for seg in event['segs']:
                                if 'utf8' in seg:
                                    text_parts.append(seg['utf8'])
                    text = ' '.join(text_parts)
        except:
            pass
        
        # Remove newlines and normalize
        text = text.replace('\n', ' ')
        
        # Remove timestamp patterns
        text = re.sub(r'\[?\d{1,2}:\d{2}(?::\d{2})?\]?', '', text)
        text = re.sub(r'\(\d{1,2}:\d{2}(?::\d{2})?\)', '', text)
        text = re.sub(r'\d{2}:\d{2}:\d{2}\.\d{3}\s*-->\s*\d{2}:\d{2}:\d{2}\.\d{3}', '', text)
        
        # Remove VTT/SRT artifacts
        text = re.sub(r'WEBVTT\s*', '', text)
        text = re.sub(r'Kind:\s*captions', '', text, flags=re.IGNORECASE)
        text = re.sub(r'Language:\s*\w+', '', text, flags=re.IGNORECASE)
        
        # Remove common caption artifacts
        artifacts = ['[Music]', '[Applause]', '[Laughter]', '[MUSIC]', '[APPLAUSE]', 
                    '[LAUGHTER]', '&nbsp;', '<c>', '</c>', '<i>', '</i>', '<b>', '</b>']
        for artifact in artifacts:
            text = text.replace(artifact, '')
        
        # Remove multiple spaces
        text = re.sub(r'\s+', ' ', text)
        
        # Fix common punctuation issues
        text = re.sub(r'\s+([.,!?;:])', r'\1', text)  # Remove space before punctuation
        text = re.sub(r'([.,!?;:])\s*([.,!?;:])', r'\1', text)  # Remove duplicate punctuation
        
        return text.strip()
    
    @staticmethod
    def get_transcript(url: str) -> str:
        """Fetch transcript from YouTube URL with fallback"""
        video_id = YouTubeService.extract_video_id(url)
        
        # Method 1: Try official captions (cleanest)
        try:
            print(f"📺 Fetching captions for video ID: {video_id}")
            
            # Try manual captions first (higher quality)
            transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)
            
            try:
                # Prefer manually created transcripts
                transcript = transcript_list.find_manually_created_transcript(['en'])
                transcript_data = transcript.fetch()
            except:
                # Fall back to auto-generated
                transcript = transcript_list.find_generated_transcript(['en'])
                transcript_data = transcript.fetch()
            
            # Extract and clean text
            text = " ".join([item['text'] for item in transcript_data])
            text = YouTubeService.clean_transcript(text)
            
            print(f"✅ Fetched {len(text)} characters from YouTube captions")
            return text
            
        except (TranscriptsDisabled, NoTranscriptFound) as e:
            print(f"⚠️ No captions available: {e}")
            return YouTubeService._fallback_ytdlp(url, video_id)
        except Exception as e:
            print(f"⚠️ Caption fetch failed: {e}")
            return YouTubeService._fallback_ytdlp(url, video_id)
    
    @staticmethod
    def _fallback_ytdlp(url: str, video_id: str) -> str:
        """Fallback: Use yt-dlp to extract subtitles"""
        try:
            print("🔄 Attempting fallback with yt-dlp...")
            ydl_opts = {
                'skip_download': True,
                'writesubtitles': True,
                'writeautomaticsub': True,
                'subtitleslangs': ['en'],
                'quiet': True,
                'no_warnings': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                # Try subtitles
                subtitles = info.get('subtitles', {}) or info.get('automatic_captions', {})
                
                if 'en' in subtitles:
                    subtitle_url = subtitles['en'][0]['url']
                    import requests
                    response = requests.get(subtitle_url)
                    
                    text = response.text
                    text = YouTubeService.clean_transcript(text)
                    
                    print(f"✅ Extracted {len(text)} characters via yt-dlp")
                    return text
            
            raise Exception("No subtitles found")
            
        except Exception as e:
            raise Exception(f"Could not fetch YouTube transcript. Video may not have captions. Error: {str(e)}")

youtube_service = YouTubeService()