"""
Google Gemini model integration.

This module owns model initialization and text generation so workflow nodes
do not depend directly on the provider SDK.
"""
from google import genai

from app.config.settings import settings
from app.prompts.system_prompt import get_system_prompt


class GeminiProvider:
    """Small async wrapper around Google's Gemini generative model."""

    def __init__(self):
        self.client = None
        if settings.gemini_api_key:
            self.client = genai.Client(api_key=settings.gemini_api_key)
            self.model_name = settings.gemini_model

    async def generate(self, user_message: str, context: str = "") -> str:
        if self.client is None:
            raise RuntimeError(
                "Gemini is not configured. Set GEMINI_API_KEY in backend/.env."
            )

        prompt = (
            get_system_prompt()
            + "\n\nConversation context:\n"
            + (context or "No additional context.")
            + "\n\nUser message:\n"
            + user_message
            + "\n\nRespond directly and helpfully. Ask at most one focused "
              "follow-up question if more information is needed."
        )
        response = await self.client.aio.models.generate_content(
            model=self.model_name,
            contents=prompt,
        )
        text = getattr(response, "text", "")
        if not text or not text.strip():
            raise RuntimeError("Gemini returned an empty response.")
        return text.strip()


gemini = GeminiProvider()
