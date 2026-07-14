import os
from typing import Optional
from google import genai
from google.genai import types
from ai.base_provider import BaseAIProvider

class GeminiProvider(BaseAIProvider):
    """
    Google Gemini API implementation of the BaseAIProvider.
    Uses the modern google-genai SDK.
    """

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.client_configured = False
        self.client = None
        if self.api_key:
            try:
                # Initialize the Client wrapper from the new SDK
                self.client = genai.Client(api_key=self.api_key)
                self.client_configured = True
            except Exception as e:
                print(f"Error configuring Gemini client: {e}")

    def validate_connection(self) -> bool:
        if not self.api_key or not self.client_configured or not self.client:
            return False
        try:
            # Call models.generate_content on client
            response = self.client.models.generate_content(
                model="gemini-3.5-flash",
                contents="API key validation. Reply with 'OK'.", 
                config=types.GenerateContentConfig(
                    max_output_tokens=5,
                    temperature=0.0
                )
            )
            return response.text is not None and len(response.text.strip()) > 0
        except Exception as e:
            print(f"Gemini API validation failed: {e}")
            return False

    def generate_research_memo(self, company_name: str, additional_context: str = "", temperature: float = 0.2) -> str:
        if not self.api_key or not self.client_configured or not self.client:
            raise ValueError("Gemini API key is not configured or is invalid. Please check your .env settings.")

        # Default model is gemini-3.5-flash for balanced speed and intelligence in 2026
        model_name = "gemini-3.5-flash"

        # Compile context details
        if additional_context:
            context_section = f"""
Additional context and raw documents uploaded by the user:
=========================================
{additional_context}
=========================================
INSTRUCTION: You must prioritize and synthesize the information from the raw documents above, and merge it with your general knowledge to construct the memo.
"""
        else:
            context_section = """
INSTRUCTION: Generate the report based on your broad pre-trained industry knowledge of the company. State clearly where estimates are used or if a fact should be cross-referenced in the latest regulatory reports.
"""

        prompt = f"""You are a senior investment research analyst. Generate a structured investment research memo for: {company_name}.

{context_section}

Generate a comprehensive, information-dense, and professional report. Follow the markdown structure below EXACTLY. Do not skip any section.

Use professional, formal tone. Do not use generic filler words. Ensure high density of business insights.

---

# Investment Research Memo: {company_name}
*CONFIDENTIAL — INTERNAL INVESTMENT RESEARCH TEAM USE ONLY*

## Company Overview
- Provide a summary of {company_name}, its primary industry, stock ticker (if public), and headquarter location.
- Concisely explain its core value proposition.

## Business Summary
- Detail the company's business model (how it generates revenue, primary products/services, and pricing strategy).
- Describe the key customer segments and distribution channels.

## Growth Opportunities
- List 3 to 5 clear, actionable growth drivers (e.g., expansion into new markets, pending product releases, secular tailwinds, acquisitions) with details on why they matter.

## Key Information
Provide a Markdown table showing key details:
| Category | Details |
|---|---|
| Key Executives | [List CEOs, founders, or chief executives] |
| Competitors | [List top 2-3 direct/indirect competitors] |
| Market Position | [Describe estimated market share/positioning] |
| Primary Products | [Summarize top product lines or segments] |

## Risks
- Outline critical risks (e.g., competitive pressure, supply chain bottlenecks, regulatory/compliance changes, macroeconomic headwinds, technological shifts).

## Questions for Further Research
- Suggest 3 to 5 strategic questions that the research team should investigate next to validate this investment thesis (e.g., management questions, channel checks).

## AI Verification Checklist
Generate a markdown checklist (`- [ ]`) of specific data points or facts from the above analysis that the analyst MUST manually verify before publishing. Example:
- [ ] Confirm latest annual revenues and profit margins against SEC filings.
- [ ] Validate competitors' recent market actions.
- [ ] Check patent or regulatory approval status mentioned.

## AI Limitations & Disclaimer
Provide the following notice:
- **Disclaimer**: This memo is a preliminary draft compiled by artificial intelligence. AI models are subject to errors, hallucinations, and outdated information.
- **Critical Notice**: This tool assists investment research by accelerating information organization and summarization. Human judgment remains essential for investment decisions. Do not make investment choices based solely on this output.
"""

        try:
            response = self.client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature,
                )
            )
            return response.text
        except Exception as e:
            raise RuntimeError(f"Error calling Gemini API: {str(e)}")
