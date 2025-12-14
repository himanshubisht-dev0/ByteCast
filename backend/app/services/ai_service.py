import os
import logging
import requests
import openai
from typing import Dict, Any, Optional

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AIService:
    def __init__(self):
        # Initialize OpenAI client
        openai_api_key = os.getenv("Open_AI_API")
        if not openai_api_key:
            logger.warning("OpenAI API key not found in environment variables")
        else:
            openai.api_key = openai_api_key
            self.openai_client = openai.OpenAI(api_key=openai_api_key)
        
        # Initialize DeepSeek API key
        self.deepseek_api_key = os.getenv("DEEPSEEK_API")
        if not self.deepseek_api_key:
            logger.warning("DeepSeek API key not found in environment variables")
    
    async def generate_summary(self, transcript: str, model_choice: str = "openai") -> Dict[str, Any]:
        """
        Generate a summary of the transcript using the selected AI model.
        
        Args:
            transcript: The text to summarize
            model_choice: The AI model to use ('openai' or 'deepseek')
            
        Returns:
            Dictionary containing the summary and any additional information
        """
        try:
            if model_choice.lower() == "openai":
                return await self._generate_openai_summary(transcript)
            elif model_choice.lower() == "deepseek":
                return await self._generate_deepseek_summary(transcript)
            else:
                logger.warning(f"Unsupported model choice: {model_choice}. Falling back to OpenAI.")
                return await self._generate_openai_summary(transcript)
        except Exception as e:
            logger.error(f"Error generating summary: {str(e)}")
            return {"error": f"Failed to generate summary: {str(e)}"}
    
    async def _generate_openai_summary(self, transcript: str) -> Dict[str, Any]:
        """Generate summary using OpenAI models"""
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that summarizes content."},
                    {"role": "user", "content": f"Please provide a concise summary of the following transcript: {transcript}"}
                ],
                max_tokens=500
            )
            
            summary = response.choices[0].message.content
            return {
                "summary": summary,
                "model": "openai",
                "tokens_used": response.usage.total_tokens
            }
        except Exception as e:
            logger.error(f"OpenAI summary generation error: {str(e)}")
            raise
    
    async def _generate_deepseek_summary(self, transcript: str) -> Dict[str, Any]:
        """Generate summary using DeepSeek models"""
        try:
            # DeepSeek API endpoint
            url = "https://api.deepseek.com/v1/chat/completions"
            
            # Headers for the request
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.deepseek_api_key}"
            }
            
            # Payload for the request
            payload = {
                "model": "deepseek-chat",  # or another appropriate model name
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant that summarizes content."},
                    {"role": "user", "content": f"Please provide a concise summary of the following transcript: {transcript}"}
                ],
                "max_tokens": 500
            }
            
            # Make the API request
            response = requests.post(url, headers=headers, json=payload)
            response_data = response.json()
            
            if response.status_code != 200:
                raise Exception(f"DeepSeek API error: {response_data.get('error', {}).get('message', 'Unknown error')}")
            
            summary = response_data["choices"][0]["message"]["content"]
            return {
                "summary": summary,
                "model": "deepseek",
                "tokens_used": response_data.get("usage", {}).get("total_tokens", 0)
            }
        except Exception as e:
            logger.error(f"DeepSeek summary generation error: {str(e)}")
            raise
    
    async def generate_text_to_speech(self, text: str) -> Optional[bytes]:
        """
        Convert text to speech using OpenAI's TTS model
        
        Args:
            text: The text to convert to speech
            
        Returns:
            Audio data as bytes or None if an error occurs
        """
        try:
            response = self.openai_client.audio.speech.create(
                model="tts-1",
                voice="alloy",
                input=text
            )
            
            # Get the audio content
            audio_data = response.content
            return audio_data
        except Exception as e:
            logger.error(f"TTS generation error: {str(e)}")
            return None