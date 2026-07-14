import os
import datetime
import streamlit as st
from dotenv import load_dotenv

# Import custom modules
from ai import get_provider
from utils import (
    apply_custom_theme,
    render_terminal_ribbon,
    render_analyst_disclaimer,
    extract_text_from_file,
    get_file_metadata,
    parse_checklist_items
)

# Load environment variables on startup
load_dotenv()

# Configure Streamlit page options (Bloomberg-style layout density)
st.set_page_config(
    page_title="AI Investment Research Assistant",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply customized CSS styling (Notion spacing, Bloomberg tables, Stripe colors)
apply_custom_theme()

# Initialize session state variables to prevent resetting on Streamlit runs
if "memo_text" not in st.session_state:
    st.session_state.memo_text = None
if "company_name" not in st.session_state:
    st.session_state.company_name = None
if "checklist_items" not in st.session_state:
    st.session_state.checklist_items = []
if "checked_items" not in st.session_state:
    st.session_state.checked_items = {}

# ----------------- SIDEBAR CONFIGURATIONS -----------------
st.sidebar.markdown("## 📊 Portfolio Assistant")
st.sidebar.markdown(
    "<span style='color: #8b949e; font-size: 12px;'>Internal Analyst Tool for workflow automation & research organization.</span>", 
    unsafe_allow_html=True
)
st.sidebar.markdown("---")

st.sidebar.subheader("AI Engine Setup")
provider_choice = st.sidebar.selectbox(
    "Active AI Provider", 
    ["Google Gemini", "OpenAI"],
    help="Select the AI service provider. Google Gemini serves as the primary provider."
)

# Retrieve local env credentials
env_gemini_key = os.getenv("GEMINI_API_KEY")
env_openai_key = os.getenv("OPENAI_API_KEY")

api_key = None
model_name = ""

# Handle overrides or env values
if provider_choice == "Google Gemini":
    key_override = st.sidebar.text_input(
        "Gemini API Key Override", 
        type="password", 
        placeholder="Using GEMINI_API_KEY from .env"
    )
    api_key = key_override if key_override else env_gemini_key
    model_name = "gemini-3.5-flash"  # Updated to 3.5 for 2026 key support
else:
    key_override = st.sidebar.text_input(
        "OpenAI API Key Override", 
        type="password", 
        placeholder="Using OPENAI_API_KEY from .env"
    )
    api_key = key_override if key_override else env_openai_key
    model_name = "gpt-4o-mini"

# Validate connection state and render status indicator
api_connected = False
if api_key:
    try:
        provider_client = get_provider(provider_choice, api_key=api_key)
        # Using cache here isn't simple, but a quick test checks connection
        api_connected = provider_client.validate_connection()
    except Exception:
        api_connected = False

# Connection Indicator UI
if api_connected:
    st.sidebar.markdown(
        '<div style="background-color: rgba(46, 164, 79, 0.1); border: 1px solid #2ea44f; border-radius: 4px; padding: 8px 12px; color: #2ea44f; font-size: 12px; font-weight: 600; margin-bottom: 15px;">'
        '● ENGINE CONNECTED & READY'
        '</div>',
        unsafe_allow_html=True
    )
else:
    if not api_key:
        st.sidebar.markdown(
            '<div style="background-color: rgba(240, 136, 59, 0.1); border: 1px solid #f0883b; border-radius: 4px; padding: 8px 12px; color: #f0883b; font-size: 12px; font-weight: 600; margin-bottom: 15px;">'
            '▲ API KEY NOT DETECTED'
            '</div>',
            unsafe_allow_html=True
        )
    else:
        st.sidebar.markdown(
            '<div style="background-color: rgba(248, 113, 113, 0.1); border: 1px solid #f87171; border-radius: 4px; padding: 8px 12px; color: #f87171; font-size: 12px; font-weight: 600; margin-bottom: 15px;">'
            '✖ CONNECTION FAILED'
            '</div>',
            unsafe_allow_html=True
        )

# Generation hyperparameters
st.sidebar.subheader("Parameters")
temperature = st.sidebar.slider(
    "Creativity (Temperature)", 
    min_value=0.0, 
    max_value=1.0, 
    value=0.2, 
    step=0.05,
    help="Lower values yield more factual/analytical results; higher values yield creative language structure."
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    "<div style='font-size: 11px; color: #8b949e; line-height: 1.4;'>"
    "<strong>Audit Protocol:</strong> Investment analysts are required to check off the AI Verification Checklist "
    "before generating the final verified research memorandum."
    "</div>",
    unsafe_allow_html=True
)


# ----------------- MAIN PANEL WORKSPACE -----------------

# Render terminal indicator ribbon
render_terminal_ribbon(provider_choice, model_name)

# Render mandatory warning banner
render_analyst_disclaimer()

# Notion-style visual layout tabs
tab_draft, tab_audit = st.tabs(["📝 Draft Research Memo", "🔍 Analyst Auditor Workspace"])

# Tab 1: Draft Research Memo Setup
with tab_draft:
    st.markdown("### Create Structured Research Memo")
    st.markdown(
        "Generate a structured draft memo summarizing the business description, growth paths, key metrics, and risks. "
        "Provide a company name, upload a supporting raw notes document, or combine both for context-rich generation."
    )
    
    # Custom container card
    st.markdown('<div class="workspace-card">', unsafe_allow_html=True)
    
    # Inputs
    company_name_input = st.text_input(
        "Company Name & Stock Ticker", 
        placeholder="e.g. Apex Solar Technologies (AST) or NVIDIA (NVDA)",
        help="Specify the company to research."
    )
    
    uploaded_file = st.file_uploader(
        "Supporting Documents (PDF, TXT, MD)", 
        type=["pdf", "txt", "md"],
        help="Provide additional text/PDF files with unstructured data to prioritize facts."
    )
    
    # File processing visual helper
    file_contents = ""
    if uploaded_file is not None:
        raw_bytes = uploaded_file.read()
        fname, fsize = get_file_metadata(uploaded_file.name, raw_bytes)
        st.markdown(f"📎 *File Attached:* **{fname}** ({fsize} KB)")
        try:
            file_contents = extract_text_from_file(uploaded_file.name, raw_bytes)
        except Exception as e:
            st.error(f"Failed to read file: {e}")
            
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Generation Controller
    generate_btn = st.button("Generate Investment Memo", type="primary", use_container_width=True)
    
    if generate_btn:
        # Input Validation
        if not company_name_input.strip() and not file_contents.strip():
            st.error("Error: Please provide a Company Name or upload a supporting document to proceed.")
        elif not api_key:
            st.error("Error: API Key is missing for the selected provider. Add it to your .env file or input it in the sidebar.")
        elif not api_connected:
            st.error("Error: Connection validation failed. Please check your credentials or network availability.")
        else:
            # Execute Generation Flow with step logs
            with st.status("Analyzing materials and writing memo...", expanded=True) as status_indicator:
                try:
                    status_indicator.update(label="Configuring client provider...", state="running")
                    provider = get_provider(provider_choice, api_key=api_key)
                    
                    status_indicator.update(label="Preprocessing research context...", state="running")
                    # Set default name if empty but file uploaded
                    cname = company_name_input.strip() if company_name_input.strip() else "Uploaded Document Analysis"
                    
                    status_indicator.update(label="Querying language engine (generating sections)...", state="running")
                    result_memo = provider.generate_research_memo(
                        company_name=cname,
                        additional_context=file_contents,
                        temperature=temperature
                    )
                    
                    # Store variables in session state to prevent refresh losses
                    status_indicator.update(label="Parsing verification checklists...", state="running")
                    st.session_state.memo_text = result_memo
                    st.session_state.company_name = cname
                    
                    parsed_items = parse_checklist_items(result_memo)
                    st.session_state.checklist_items = parsed_items
                    # Reset checkoff status
                    st.session_state.checked_items = {item: False for item in parsed_items}
                    
                    status_indicator.update(label="Memo creation complete!", state="complete")
                    st.success("Draft memo successfully compiled! Click the 'Analyst Auditor Workspace' tab to audit and sign off.")
                except Exception as ex:
                    status_indicator.update(label="Compilation failed.", state="error")
                    st.error(f"Process Error: {str(ex)}")

# Tab 2: Analyst Review & Audit Board
with tab_audit:
    if not st.session_state.memo_text:
        st.info("No research memo draft detected. Please complete the details on the 'Draft Research Memo' tab first.")
    else:
        # Split workspace layout: Left (Draft Memo), Right (Checklist auditor)
        col_memo, col_audit = st.columns([3, 2], gap="large")
        
        with col_memo:
            st.markdown(f"### 📋 Research Memo Draft: {st.session_state.company_name}")
            st.markdown("*Review the generated report sections carefully. Auditing must be conducted on the right panel.*")
            
            # Workspace card for Notion aesthetic
            st.markdown('<div class="workspace-card">', unsafe_allow_html=True)
            st.markdown(st.session_state.memo_text)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Download draft raw text
            st.download_button(
                label="📥 Download Draft Memo (Markdown)",
                data=st.session_state.memo_text,
                file_name=f"draft_memo_{st.session_state.company_name.lower().replace(' ', '_')}.md",
                mime="text/markdown",
                use_container_width=True
            )
            
        with col_audit:
            st.markdown("### 🔍 Verification Ledger")
            st.markdown(
                "You must verify the financial metrics, executive names, and market dynamics in the draft report "
                "against corporate filings (e.g., 10-K, press announcements) before sign-off."
            )
            
            st.markdown('<div class="workspace-card" style="padding: 15px;">', unsafe_allow_html=True)
            
            # Interactive Checklist implementation
            st.markdown("**Pending Verification Checklist:**")
            
            # Streamlit triggers a script re-run when clicking a checkbox.
            # We map checkboxes to st.session_state.checked_items to preserve audit records.
            for idx, item in enumerate(st.session_state.checklist_items):
                # Unique key for widgets
                widget_key = f"chk_{idx}_{hash(item)}"
                val = st.checkbox(
                    item, 
                    value=st.session_state.checked_items.get(item, False),
                    key=widget_key
                )
                st.session_state.checked_items[item] = val
                
            # Audit progress calculations
            total_items = len(st.session_state.checklist_items)
            checked_count = sum(1 for itm in st.session_state.checklist_items if st.session_state.checked_items.get(itm, False))
            completion_rate = checked_count / total_items if total_items > 0 else 0.0
            
            st.markdown("---")
            st.markdown(f"**Audit Progress: {checked_count} of {total_items} items confirmed**")
            st.progress(completion_rate)
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Final Audit Verdict & Signed Memorandum Download
            if checked_count == total_items:
                st.markdown(
                    '<div style="background-color: rgba(46, 164, 79, 0.1); border-left: 4px solid #2ea44f; border-radius: 4px; padding: 12px; margin-bottom: 20px; color: #2ea44f; font-size: 13px; font-weight: 500;">'
                    '✔ VERIFICATION APPROVED<br/>'
                    '<span style="font-size: 11.5px; color: #8b949e; font-weight: 400;">'
                    'All assertions audited. The report is approved for internal circulation.'
                    '</span>'
                    '</div>',
                    unsafe_allow_html=True
                )
                
                # Assemble signed research report
                signed_header = (
                    f"# APPROVED INVESTMENT RESEARCH MEMO: {st.session_state.company_name}\n"
                    f"*STATUS: AUDITED & COMPLIANCE SIGNED OFF BY ANALYST*\n"
                    f"*VERIFICATION DATE: {datetime.date.today().strftime('%B %d, %Y')}*\n"
                    f"*VERIFIED LEDGER: Approved with {total_items}/{total_items} checklist confirmations.*\n\n"
                    "---"
                )
                
                final_document = f"{signed_header}\n\n{st.session_state.memo_text}\n\n"
                
                st.download_button(
                    label="📥 Download Signed & Verified Memo",
                    data=final_document,
                    file_name=f"verified_memo_{st.session_state.company_name.lower().replace(' ', '_')}.md",
                    mime="text/markdown",
                    use_container_width=True
                )
            else:
                remaining = total_items - checked_count
                st.markdown(
                    f'<div style="background-color: rgba(240, 136, 59, 0.1); border-left: 4px solid #f0883b; border-radius: 4px; padding: 12px; margin-bottom: 20px; color: #f0883b; font-size: 13px; font-weight: 500;">'
                    f'▲ DRAFT REPORT AUDIT IN PROGRESS<br/>'
                    f'<span style="font-size: 11.5px; color: #8b949e; font-weight: 400;">'
                    f'Waiting on verification of {remaining} items. Approve all items to download final memo.'
                    f'</span>'
                    f'</div>',
                    unsafe_allow_html=True
                )
                
                # Inactive button state helper
                st.button("Download Signed & Verified Memo (Audit Incomplete)", disabled=True, use_container_width=True)
