import re
import requests
import openai
from logging_config import get_logger

logger = get_logger()

class VoiceToImageAgent:
    def __init__(self, openai_api_key: str):
        """
        Initialize the Voice→Image agent with OpenAI client.
        """
        logger.info("Initializing VoiceToImageAgent with provided OpenAI key")
        self.client = openai.OpenAI(api_key=openai_api_key)

    def transcribe_audio(self, audio_bytes: bytes, format: str = "wav") -> str:
        """
        Transcribe audio to text using OpenAI Whisper.
        """
        try:
            logger.info("Writing audio bytes to temp_audio.wav for transcription")
            with open("temp_audio.wav", "wb") as f:
                f.write(audio_bytes)
            with open("temp_audio.wav", "rb") as audio_file:
                logger.info("Sending audio file to Whisper transcription API")
                transcription = self.client.audio.transcriptions.create(
                    model="whisper-1", file=audio_file
                )
            logger.info("Transcription completed")
            logger.debug(f"Transcription result: {getattr(transcription, 'text', None)}")
            return transcription.text.strip()
        except Exception as e:
            logger.error(f"Transcription failed: {e}", exc_info=True)
            raise RuntimeError(f"Transcription failed: {e}")

    def sanitize_prompt(self, text: str) -> str:
        """
        Clean the transcribed text to ensure it complies with OpenAI safety policies.
        Removes or replaces sensitive or risky words.
        """
        logger.debug(f"Sanitizing prompt text: {text}")
        banned_words = [
            "naked", "blood", "kill", "gun", "weapon", "sex", "death", "suicide", "drug",
            "politic", "religion", "terror", "fight", "murder", "war", "injury", "body",
            "violence", "shoot", "dead", "attack", "crime"
        ]

        clean_text = text.lower()
        for w in banned_words:
            clean_text = re.sub(rf"\b{w}\b", "", clean_text, flags=re.IGNORECASE)

        # Remove symbols and excessive spaces
        clean_text = re.sub(r"[^a-zA-Z0-9\s,\.]", "", clean_text)
        clean_text = re.sub(r"\s+", " ", clean_text).strip()

        result = f"A friendly, creative and artistic interpretation of: {clean_text}"
        logger.debug(f"Sanitized prompt result: {result}")
        return result

    def generate_image(self, image_prompt: str) -> bytes:
        """
        Generate image with safety filter and fallback if OpenAI flags prompt.
        """
        try:
            safe_prompt = self.sanitize_prompt(image_prompt)
            logger.info("Requesting image generation from OpenAI images API")
            logger.debug(f"Image prompt: {safe_prompt}")
            print(f"[INFO] Generating image with prompt: {safe_prompt}")

            resp = self.client.images.generate(
                model="dall-e-3",
                prompt=safe_prompt,
                size="1024x1024",
                quality="hd"
            )
            image_url = resp.data[0].url
            logger.info(f"Image generated, URL: {image_url}")
            print("[INFO] Image successfully generated.")
            return requests.get(image_url).content

        except openai.BadRequestError:
            logger.warning("OpenAI BadRequestError caught — trying fallback prompt")
            print("[WARNING] OpenAI flagged prompt — retrying with fallback prompt.")
            fallback_prompt = (
                "A calm, abstract, artistic landscape with soft lighting and bright colors."
            )
            try:
                resp = self.client.images.generate(
                    model="dall-e-3",
                    prompt=fallback_prompt,
                    size="1024x1024",
                    quality="hd"
                )
                image_url = resp.data[0].url
                logger.info("Fallback image generated successfully")
                print("[INFO] Fallback image generated successfully.")
                return requests.get(image_url).content
            except Exception as e2:
                logger.error(f"Fallback image generation failed: {e2}", exc_info=True)
                raise RuntimeError(f"Image generation failed even with fallback: {e2}")

        except Exception as e:
            logger.error(f"Image generation failed: {e}", exc_info=True)
            raise RuntimeError(f"Image generation failed: {e}")
