"""
CodeShot - AI Code Screenshot Explainer
========================================
Main Streamlit Application with Anthropic-inspired dark theme
Modular architecture using separate utilities.
"""

import streamlit as st
from PIL import Image
import time
import config
from moondream_handler import MoondreamHandler
from code_processor import CodeProcessor
from explainer import Explainer
from utils import resize_image, validate_image, format_code_for_display

# ============================================
# PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title=config.PAGE_TITLE,
    page_icon=config.PAGE_ICON,
    layout=config.LAYOUT,
    initial_sidebar_state="expanded"
)

# ============================================
# CUSTOM CSS - ANTHROPIC DARK THEME
# ============================================

st.markdown("""
<style>
    /* Anthropic Dark Theme Colors */
    :root {
        --bg-primary: #1a1a1a;
        --bg-secondary: #2d2d2d;
        --bg-tertiary: #3a3a3a;
        --text-primary: #e8e8e8;
        --text-secondary: #a8a8a8;
        --accent-orange: #C15F3C;
        --accent-hover: #d67350;
        --border-color: #404040;
    }
    
    /* Main background */
    .stApp {
        background-color: var(--bg-primary);
        color: var(--text-primary);
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: var(--bg-secondary);
        border-right: 1px solid var(--border-color);
    }
    
    /* Headers */
    h1, h2, h3 {
        color: var(--text-primary) !important;
        font-weight: 600;
    }
    
    /* Buttons */
    .stButton > button {
        background-color: var(--accent-orange);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 500;
        transition: all 0.2s ease;
    }
    
    .stButton > button:hover {
        background-color: var(--accent-hover);
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(193, 95, 60, 0.3);
    }
    
    /* File uploader */
    [data-testid="stFileUploader"] {
        background-color: var(--bg-secondary);
        border: 2px dashed var(--border-color);
        border-radius: 12px;
        padding: 2rem;
    }
    
    /* Code blocks */
    .stCodeBlock {
        background-color: var(--bg-tertiary) !important;
        border-radius: 8px;
        border: 1px solid var(--border-color);
    }
    
    /* Info boxes */
    .stAlert {
        background-color: var(--bg-secondary);
        border-left: 4px solid var(--accent-orange);
        border-radius: 8px;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        color: var(--accent-orange);
        font-size: 1.5rem;
        font-weight: 600;
    }
    
    /* Custom card */
    .custom-card {
        background-color: var(--bg-secondary);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--bg-primary);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--border-color);
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--accent-orange);
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# SESSION STATE INITIALIZATION
# ============================================

if 'model_handler' not in st.session_state:
    st.session_state.model_handler = MoondreamHandler()
    st.session_state.connected = False
    st.session_state.extracted_code = None
    st.session_state.detected_language = None
    st.session_state.uploaded_image = None
    st.session_state.show_explanation = False

# ============================================
# SIDEBAR
# ============================================

with st.sidebar:
    st.markdown("### 💻 CodeShot")
    st.markdown("*AI Code Screenshot Explainer*")
    st.markdown("---")
    
    # Connection status
    st.markdown("#### 🔌 Connection")
    if not st.session_state.model_handler.connected:
        if st.button("Connect to Moondream Station", use_container_width=True):
            with st.spinner("Connecting..."):
                try:
                    success = st.session_state.model_handler.load_model()
                    if success:
                        st.session_state.connected = True
                        st.success("✓ Connected!")
                        time.sleep(1)
                        st.rerun()
                except RuntimeError as e:
                    st.error(str(e))
    else:
        st.success(f"✓ Connected to Station")
        st.caption(f"Endpoint: {st.session_state.model_handler.endpoint}")
        if config.SHOW_RAM_USAGE:
             ram = st.session_state.model_handler.get_ram_usage()
             st.caption(f"App RAM: {ram:.2f} GB")
    
    st.markdown("---")
    
    # Settings
    st.markdown("#### ⚙️ Settings")
    
    explanation_level = st.selectbox(
        "Explanation Level",
        options=list(config.EXPLANATION_LEVELS.keys()),
        index=0,
        help="Choose the level of detail for code explanations"
    )
    
    show_stats = st.checkbox("Show Statistics", value=True)
    
    st.markdown("---")
    
    # Tips & Info
    st.markdown("#### 📖 How to Use")
    st.markdown("""
    1. **Connect** to Station
    2. **Upload** screenshot
    3. **Extract** code
    4. **Explain** with AI
    """)
    
    st.markdown("---")
    st.caption("Built with Moondream 2B")
    st.caption("Runs 100% locally")

# ============================================
# MAIN CONTENT
# ============================================

# Header
st.markdown(f"# {config.PAGE_TITLE}")
st.markdown("### Extract code from screenshots with AI")
st.markdown("---")

# Check connection
if not st.session_state.connected:
    st.warning("⚠️ Please connect to Moondream Station using the sidebar")
    st.info("""
    **Getting Started:**
    1. Make sure Moondream Station is running
    2. Click 'Connect to Moondream Station' in the sidebar
    3. Upload your code screenshot
    """)
    st.stop()

# Main layout - Two columns
col1, col2 = st.columns([1, 1], gap="large")

# ============================================
# LEFT COLUMN - UPLOAD
# ============================================

with col1:
    st.markdown("### 📸 Upload Screenshot")
    
    uploaded_file = st.file_uploader(
        "Choose a code screenshot",
        type=['png', 'jpg', 'jpeg'],
        help="Upload a screenshot containing code",
        label_visibility="collapsed"
    )
    
    if uploaded_file:
        # Validate image
        is_valid, error_msg = validate_image(uploaded_file)
        if not is_valid:
            st.error(error_msg)
            st.stop()
            
        # Display uploaded image
        image = Image.open(uploaded_file)
        image = resize_image(image)
        st.session_state.uploaded_image = image
        
        st.image(image, caption="Uploaded Screenshot", use_container_width=True)
        
        # Image info
        if show_stats:
            st.markdown("#### 📊 Image Info")
            info_col1, info_col2, info_col3 = st.columns(3)
            with info_col1:
                st.metric("Width", f"{image.width}px")
            with info_col2:
                st.metric("Height", f"{image.height}px")
            with info_col3:
                file_size = len(uploaded_file.getvalue()) / 1024
                st.metric("Size", f"{file_size:.1f}KB")
        
        # Extract button
        st.markdown("---")
        if st.button("🔍 Extract Code", type="primary", use_container_width=True):
            with st.spinner("Extracting code... This may take 10-20 seconds"):
                try:
                    start_time = time.time()
                    
                    # Extract code
                    extracted_code = st.session_state.model_handler.extract_code(image)
                    
                    # Detect language (using Handler then Processor fallback)
                    detected_lang = st.session_state.model_handler.detect_language(image)
                    
                    # Fallback language detection
                    if not detected_lang or "unknown" in detected_lang.lower():
                        detected_lang = CodeProcessor.detect_language_from_code(extracted_code)
                    
                    # Clean and format
                    extracted_code = CodeProcessor.clean_ocr_artifacts(extracted_code)
                    extracted_code = CodeProcessor.fix_indentation(extracted_code, detected_lang)
                    
                    # Store in session state
                    st.session_state.extracted_code = extracted_code
                    st.session_state.detected_language = detected_lang
                    st.session_state.show_explanation = False # Reset explanation
                    
                    elapsed = time.time() - start_time
                    st.success(f"✓ Extraction complete! ({elapsed:.1f}s)")
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"Extraction failed: {str(e)}")

# ============================================
# RIGHT COLUMN - RESULTS
# ============================================

with col2:
    st.markdown("### 📝 Extracted Code")
    
    if st.session_state.extracted_code:
        # Language detection info
        lang = st.session_state.detected_language or "text"
        st.info(f"**Detected Language:** {lang}")
        
        # Display code
        st.code(st.session_state.extracted_code, language=lang.lower())
        
        # Statistics
        if show_stats:
            stats = CodeProcessor.count_lines(st.session_state.extracted_code)
            stat_col1, stat_col2, stat_col3 = st.columns(3)
            with stat_col1:
                st.metric("Total Lines", stats['total'])
            with stat_col2:
                st.metric("Code Lines", stats['non_empty'])
            with stat_col3:
                st.metric("Comments", stats['comments'])
        
        # Action buttons
        st.markdown("---")
        btn_col1, btn_col2 = st.columns(2)
        
        with btn_col1:
            st.download_button(
                label="📥 Download Code",
                data=st.session_state.extracted_code,
                file_name=f"extracted_code.{lang.lower()}",
                mime="text/plain",
                use_container_width=True
            )
        
        with btn_col2:
            if st.button("🧠 Explain Code", type="primary", use_container_width=True):
                st.session_state.show_explanation = True
        
        # Explanation section
        if st.session_state.show_explanation:
            st.markdown("---")
            st.markdown("### 💡 Code Explanation")
            
            with st.spinner("Generating explanation..."):
                # Use Explainer module
                explanation_prompt = Explainer.explain_code(
                    st.session_state.extracted_code, 
                    lang, 
                    explanation_level
                )
                
                # Show template
                st.markdown(f"""
                **Analysis for {lang}:**
                
                {explanation_prompt}
                
                *Note: Integration with local LLM for full generation is coming in Phase 2.*
                """)
                
                # Bug detection button (Phase 2 feature, partially enabled)
                if st.button("🐞 Check for Bugs", use_container_width=True):
                     bug_prompt = Explainer.generate_bug_report_template(
                         st.session_state.extracted_code, lang
                     )
                     st.text_area("Bug Check Prompt", bug_prompt, height=150)
                     st.caption("Copy this prompt to an LLM for bug analysis.")

    else:
        # Empty state
        st.markdown("""
        <div class="custom-card">
            <h4 style="color: #a8a8a8; text-align: center;">No code extracted yet</h4>
            <p style="color: #808080; text-align: center;">Upload a screenshot and click 'Extract Code' to begin</p>
        </div>
        """, unsafe_allow_html=True)

#Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #808080; padding: 2rem 0;">
    <p>Built with Moondream 2B • Runs 100% locally • Zero API costs</p>
</div>
""", unsafe_allow_html=True)
