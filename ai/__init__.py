from ai.base_provider import BaseAIProvider
from ai.gemini_client import GeminiProvider
from ai.openai_client import OpenAIProvider

def get_provider(provider_name: str, api_key: str = None) -> BaseAIProvider:
    """
    Factory function to load the specified AI Provider.

    Args:
        provider_name (str): Either 'Google Gemini' or 'OpenAI'.
        api_key (str): Optional override for the provider's API key.

    Returns:
        BaseAIProvider: An instance of the requested AI client provider.
    """
    normalized_name = provider_name.lower().strip()
    if "gemini" in normalized_name or "google" in normalized_name:
        return GeminiProvider(api_key=api_key)
    elif "openai" in normalized_name:
        return OpenAIProvider(api_key=api_key)
    else:
        raise ValueError(f"Unsupported provider specified: {provider_name}")
