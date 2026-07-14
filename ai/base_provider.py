from abc import ABC, abstractmethod

class BaseAIProvider(ABC):
    """
    Abstract base class for all AI Providers.
    Ensures that switching between Google Gemini, OpenAI, or other providers
    follows the same method signatures and interface.
    """

    @abstractmethod
    def generate_research_memo(self, company_name: str, additional_context: str = "", temperature: float = 0.2) -> str:
        """
        Generates a structured investment research memo based on the company name
        and any optional raw document context.

        Args:
            company_name (str): Name/ticker of the target company.
            additional_context (str): Text extracted from uploaded files or extra notes.
            temperature (float): Controls the creativity of the output. Higher is more creative.

        Returns:
            str: A formatted Markdown report containing all required sections.
        """
        pass

    @abstractmethod
    def validate_connection(self) -> bool:
        """
        Checks if the provider's API key is set and valid by making a minimal test call.

        Returns:
            bool: True if the connection is active and working, False otherwise.
        """
        pass
