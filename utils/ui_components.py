import re
from typing import List
import streamlit as st

def apply_custom_theme():
    """
    Applies custom CSS styling to the Streamlit app to create a professional,
    high-density analyst interface combining Bloomberg, Notion, and Stripe aesthetics.
    """
    css = """
    <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

        /* Main typography overrides */
        .stApp {
            font-family: 'Inter', sans-serif;
        }

        /* Consistent typography scale */
        h1, .main-title {
            font-family: 'Inter', sans-serif;
            font-size: 2.1rem !important;
            font-weight: 700 !important;
            margin-bottom: 0.25rem !important;
        }
        h2, .section-title {
            font-family: 'Inter', sans-serif;
            font-size: 1.45rem !important;
            font-weight: 600 !important;
            margin-top: 0.8rem !important;
            margin-bottom: 0.4rem !important;
        }
        h3, .subsection-title {
            font-family: 'Inter', sans-serif;
            font-size: 1.15rem !important;
            font-weight: 600 !important;
            margin-bottom: 0.3rem !important;
        }
        p, span, label, li {
            font-size: 0.95rem;
            line-height: 1.5;
        }
        .small-caption {
            font-size: 0.82rem;
            color: #8b949e;
        }

        /* Sidebar styling for neatness */
        section[data-testid="stSidebar"] {
            border-right: 1px solid rgba(128, 128, 128, 0.1);
            background-color: rgba(20, 25, 35, 0.02);
        }

        /* Reduce Streamlit sidebar empty top space */
        [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
            padding-top: 1.5rem !important;
        }

        /* Bloomberg-style Terminal Ribbon */
        .terminal-ribbon {
            background-color: #0d1117;
            border-bottom: 2px solid #0066cc;
            border-radius: 4px;
            padding: 10px 15px;
            font-family: 'JetBrains Mono', monospace;
            font-size: 11.5px;
            color: #58a6ff;
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
        }
        .terminal-ribbon .pulse-green {
            background-color: #2ea44f;
            width: 8px;
            height: 8px;
            border-radius: 50%;
            display: inline-block;
            margin-right: 6px;
            box-shadow: 0 0 8px #2ea44f;
        }
        .terminal-ribbon .status-tag {
            display: flex;
            align-items: center;
            color: #8b949e;
        }

        /* Stripe-style Warning Callout for Human Decision Disclaimer */
        .analyst-disclaimer {
            background-color: #fff8f2;
            border-left: 4px solid #f0883b;
            border-radius: 4px;
            padding: 15px;
            margin-bottom: 20px;
            color: #333333;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        }
        [data-theme="dark"] .analyst-disclaimer {
            background-color: #1e150f;
            border-left: 4px solid #e67e22;
            color: #f3f3f3;
        }
        .disclaimer-title {
            font-weight: 700;
            font-size: 13px;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 5px;
            color: #c35c0b;
        }
        [data-theme="dark"] .disclaimer-title {
            color: #e67e22;
        }
        .disclaimer-body {
            font-size: 12.5px;
            line-height: 1.45;
        }

        /* Notion-style content sections */
        .workspace-card {
            background-color: #ffffff;
            border: 1px solid #e1e4e8;
            border-radius: 6px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.02);
        }
        [data-theme="dark"] .workspace-card {
            background-color: #0d1117;
            border: 1px solid #30363d;
            box-shadow: none;
        }

        /* Custom Button overrides */
        .stButton>button {
            border-radius: 4px;
            font-weight: 500;
            transition: all 0.2s ease;
        }

        /* Style output tables */
        .bloomberg-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
            margin: 12px 0;
        }
        .bloomberg-table th {
            background-color: #f6f8fa;
            border-bottom: 2px solid #d1d5da;
            padding: 8px 12px;
            font-weight: 600;
            text-align: left;
        }
        [data-theme="dark"] .bloomberg-table th {
            background-color: #161b22;
            border-bottom: 2px solid #30363d;
        }
        .bloomberg-table td {
            border-bottom: 1px solid #e1e4e8;
            padding: 8px 12px;
        }
        [data-theme="dark"] .bloomberg-table td {
            border-bottom: 1px solid #21262d;
        }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

def render_terminal_ribbon(provider: str, model_name: str):
    """
    Renders the Bloomberg-inspired terminal ribbon at the top of the interface.
    """
    ribbon_html = f"""
    <div class="terminal-ribbon">
        <div>SYS: ACTIVE // RESEARCH_ASSISTANT_V1.0 // MODE: ANALYSIS_WORKFLOW</div>
        <div class="status-tag">
            <span class="pulse-green"></span>
            CONNECTED TO: <strong style="color: #ffffff; margin-left: 4px;">{provider.upper()} ({model_name})</strong>
        </div>
    </div>
    """
    st.markdown(ribbon_html, unsafe_allow_html=True)

def render_analyst_disclaimer():
    """
    Renders the mandatory disclosure warning about AI limitations and human judgment.
    """
    disclaimer_html = """
    <div class="analyst-disclaimer">
        <div class="disclaimer-title">⚠️ Decisional Support Notice & Human-in-the-Loop Protocol</div>
        <div class="disclaimer-body">
            This workspace serves as a preliminary information aggregator and draft generator. 
            AI output is prone to hallucinations and lacks real-time market compliance audits. 
            <strong>No investment decisions should be made based solely on this generation.</strong> 
            All financial assertions, executives, and risks must be manually audited and signed off by a credentialed research analyst.
        </div>
    </div>
    """
    st.markdown(disclaimer_html, unsafe_allow_html=True)

def parse_checklist_items(markdown_content: str) -> List[str]:
    """
    Parses checklist items from the AI generated markdown output.
    Looks under the 'AI Verification Checklist' header or general checkbox format.
    """
    items = []
    # Search specifically within the Verification Checklist section first
    sec_match = re.search(r"## AI Verification Checklist(.*?)(?:##|$)", markdown_content, re.DOTALL | re.IGNORECASE)
    if sec_match:
        section_text = sec_match.group(1)
        for line in section_text.splitlines():
            # Matches - [ ] Item or - [x] Item
            m = re.match(r"^\s*[-*]\s*\[\s*[ xX]?\s*\]\s*(.+)", line)
            if m:
                items.append(m.group(1).strip())
    
    # Fallback to general checklist extraction if the section wasn't matches cleanly
    if not items:
        for line in markdown_content.splitlines():
            m = re.match(r"^\s*[-*]\s*\[\s*[ xX]?\s*\]\s*(.+)", line)
            if m:
                items.append(m.group(1).strip())
                
    # Fallback if no checkboxes are generated
    if not items:
        items = [
            "Verify all revenue and EBITDA figures against the latest SEC 10-K filing.",
            "Cross-check competitor list and market share shares in industry reports.",
            "Verify spelling and status of all listed Key Executives.",
            "Cross-examine regulatory risk disclosures with recent regulatory updates."
        ]
        
    return items[:8] # Limit to top 8 items to keep the dashboard dense and clean
