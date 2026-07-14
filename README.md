# AI Investment Research Assistant

A professional internal analyst tool that leverages Large Language Models (LLMs) to structure and synthesize company research. Built using Python, Streamlit, Google Gemini API, and OpenAI API, this application serves as a **decisional support system** for investment research teams—accelerating information organization while keeping human verification at the core of the workflow.

> [!IMPORTANT]
> **Regulatory & Professional Disclaimer:**  
> This tool assists investment research by accelerating information organization and summarization. **Human judgment remains essential for investment decisions.** Do not execute trades or form final investment conclusions based solely on the raw AI outputs. All facts and financial assertions must be manually verified and signed off by a credentialed analyst.

---

## 🔬 Problem Statement & Solution

**The Problem:** Investment analysts spend hours reading raw notes, site-visit notes, press announcements, and SEC filings. Organizing these disparate inputs into a cohesive, structured memo is time-consuming. However, fully delegating memo creation to AI presents compliance and accuracy challenges due to "hallucinations" and model knowledge cutoffs.

**The Solution:** This application implements a **Human-in-the-Loop Analyst Auditor Board**. The AI synthesizes unstructured notes and company names into a standard, structured memo. Simultaneously, the application parses critical facts and assumptions from the generated memo, turning them into an interactive **Verification Checklist**. The analyst must audit and check off every item against authoritative source documents (like SEC 10-K filings) before downloading the finalized, signed memo.

---

## 🌟 Key Features

1. **Dual AI API Provider Abstraction:** 
   - Primary: **Google Gemini API** (via `google-generativeai` utilizing models like `gemini-1.5-flash`).
   - Optional: **OpenAI API** (via `openai` utilizing `gpt-4o-mini`).
   - Easily swap providers via the sidebar interface.
2. **Context Synthesis (Name & File Uploads):**
   - Provide a Company Name/Ticker for web/knowledge synthesis, OR
   - Upload local raw document logs (`.pdf`, `.txt`, `.md`) containing site-visit transcripts or notes. The AI automatically parses these files (via `pypdf`) and synthesizes their contents into the final memo.
3. **Interactive Analyst Auditor Workspace:**
   - Automatically parses generated checkboxes (`- [ ]`) from the AI response.
   - Generates interactive checkbox fields in the UI.
   - Keeps track of checked items and displays audit progress via a visual status bar.
   - Restricts final document download until **100%** checklist confirmation.
4. **Bloomberg-Notion Hybrid Design Aesthetics:**
   - **Bloomberg-style** info-density: monospace status bars, API connection indicators, high-contrast tables.
   - **Notion-style** workspace tabs, cards, clean borders, and clear headings.
   - **Stripe-style** warning callouts and action buttons.
5. **Secure Key and Credential Management:**
   - Supports local `.env` setup with pre-configured `.gitignore` to prevent secret leaks.
   - Allows on-the-fly sidebar API key overrides for fast, credential-free staging tests.

---

## 🏗️ Repository Architecture

The project maintains a modular, decoupled structure allowing easy expansion (e.g. adding new document parsers or AI clients):

```
ai-investment-research-assistant/
├── app.py                     # Main Streamlit application entrypoint
├── requirements.txt           # Python package requirements
├── .env.example               # Template file for local environment credentials
├── .gitignore                 # Prevents secrets, caches, and IDE configs from being checked in
├── README.md                  # Comprehensive GitHub portfolio documentation
│
├── ai/                        # Abstracted AI Provider Layer
│   ├── __init__.py            # Provider factory helper
│   ├── base_provider.py       # Base AI Client abstract class
│   ├── gemini_client.py       # Google Gemini provider client
│   └── openai_client.py       # OpenAI provider client
│
├── utils/                     # Utility and formatting modules
│   ├── __init__.py
│   ├── doc_parser.py          # Extractor for TXT, MD, and PDFs (via pypdf)
│   └── ui_components.py       # Theme injections, layouts, and checklist parsers
│
└── samples/                   # Sample inputs for testing
    └── sample_research.txt    # Unstructured due diligence notes on Apex Solar Technologies
```

---

## 🛠️ Installation & Setup

Follow these steps to run the application locally:

### 1. Prerequisites
Ensure you have **Python 3.9+** installed. You will also need API credentials:
- **Google Gemini Key:** Get one for free at [Google AI Studio](https://aistudio.google.com/).
- **OpenAI Key (Optional):** Get one from the [OpenAI Platform](https://platform.openai.com/).

### 2. Clone the Repository
```bash
git clone https://github.com/your-username/ai-investment-research-assistant.git
cd ai-investment-research-assistant
```

### 3. Create a Virtual Environment and Install Dependencies
```bash
# Create virtual environment
python3 -m venv venv

# Activate on macOS/Linux:
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 4. Configure Secrets
Copy the template configuration file to a local `.env`:
```bash
cp .env.example .env
```
Open `.env` and fill in your keys:
```env
GEMINI_API_KEY=AIzaSyYourGeminiKeyHere
OPENAI_API_KEY=sk-proj-YourOpenAIKeyHere
```

### 5. Run the Application
Start the Streamlit server locally:
```bash
streamlit run app.py
```
This will open the web dashboard in your default browser at `http://localhost:8501`.

---

## 🔬 Walkthrough & Testing Protocol

To verify the complete workflow using the provided sample files:

1. **Verify Connection:** Once the app runs, look at the sidebar status indicator. It should show `ENGINE CONNECTED & READY` if your keys in `.env` are configured correctly.
2. **Draft a New Memo:**
   - Enter `Apex Solar Technologies` in the **Company Name & Stock Ticker** field.
   - Upload the provided sample file: [sample_research.txt](file:///Users/nah/Desktop/ai-investment-research-assistant/samples/sample_research.txt) in the **Supporting Documents** uploader.
   - Click **Generate Investment Memo**.
   - Watch the generation logs (`st.status`) compile the draft report.
3. **Audit Assertions:**
   - Once completed, go to the **Analyst Auditor Workspace** tab.
   - Review the synthesized sections on the left.
   - Navigate the checklist on the right. Verify claims (e.g. check if *David Vance* is indeed listed as CFO in the text).
   - Check off each box. Notice the progress bar moving.
4. **Approve & Download:**
   - Once all items are checked, the audit banner turns green.
   - Click **Download Signed & Verified Memo** to download the completed, compliance-approved report in Markdown format.

---

## ⚠️ Limitations & Future Work

- **Knowledge Cutoff:** The assistant relies on pretrained knowledge base data or files uploaded by the user. It cannot fetch live web data without adding a search/RAG agent.
- **File Limits:** PDF processing is currently limited to basic text extractions. Complex charts, images, and tables in financial PDFs require integration with OCR engines.
- **Future Improvements:** 
  - Integrating a vector database (RAG) to reference entire 10-K filings.
  - Adding automatic link citations back to the source PDF pages.
