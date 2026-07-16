import streamlit as st
from google import genai

# ==========================================
# 1. PAGE SETUP & EXTERNAL CSS LOADER
# ==========================================
st.set_page_config(
    page_title="Chancify | AI Future Forecaster", 
    page_icon="🔮", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Helper function to open and inject the stylesheet layout cleanly
def load_external_css(file_path):
    try:
        with open(file_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.error(f"Could not find stylesheet asset at target: {file_path}")

# Call the loader directly from the workspace root directory
load_external_css("style.css")

# Initialize persistent variables across re-renders
if "api_key" not in st.session_state:
    st.session_state["api_key"] = ""
if "selected_model" not in st.session_state:
    st.session_state["selected_model"] = "gemini-2.5-flash"

# Centralized forecasting processing logic block
def execute_forecast(claim_text):
    if not claim_text:
        st.warning("Please enter a valid query or event stream text.")
    elif not st.session_state["api_key"]:
        st.error("Missing credentials. Please check the ⚙️ System Settings page inside the navigation tray to save an API Key first!")
    else:
        with st.spinner("Decoding dataset probabilities... Please stand by."):
            try:
                client = genai.Client(api_key=st.session_state["api_key"])
                
                prompt = f"""
                You are a predictive forecasting node specializing in risk assessment and misinformation tracking.
                Analyze this claim comprehensively: "{claim_text}"
                
                Return your exact response formatted using these visual layout rules:
                
                ## 📊 Analysis Matrix Results
                
                | Assessment Category | Calculated Core Metric |
                | :--- | :--- |
                | ⚖️ Factual Truthness Index | [Provide Score 0-100]% |
                | 🎲 Probability of Manifestation | [Provide Score 0-100]% |
                
                ---
                ### 🔍 Strategic Intelligence Summary
                [Provide an accurate, clear, 3-sentence deep-dive review exploring structural drivers, engineering roadblocks, or current socio-economic trajectories.]
                """
                
                response = client.models.generate_content(
                    model=st.session_state["selected_model"],
                    contents=prompt,
                )
                
                st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
                st.markdown(response.text)
                st.markdown('</div>', unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"Execution Failure: {e}")

# ==========================================
# 2. APPLICATION NAVIGATION (SIDEBAR TRAY)
# ==========================================
with st.sidebar:
    st.markdown('<p class="brand-logo">🔮 Chancify</p>', unsafe_allow_html=True)
    st.markdown('<p class="brand-sub">AI Apocalypse Engine v1.0</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    menu_selection = st.radio(
        "Navigation Menu",
        options=["🏠 Home Dashboard", "⚙️ System Settings"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    st.markdown("### 🛰️ Core Status")
    if st.session_state["api_key"]:
        st.success("Gemini API Online")
    else:
        st.warning("API Offline (Check Settings)")

# ==========================================
# 3. INTERACTIVE RENDERING ROUTER
# ==========================================

# --- VIEW A: HOME DASHBOARD ---
if menu_selection == "🏠 Home Dashboard":
    st.title("Welcome to Chancify")
    st.write("Your unified tracking hub for monitoring existential events, automated news auditing, and societal metrics.")
    
    # Showcase the predictive query area prominently as requested
    st.markdown('### 🔍 Real-Time Predictive Search')
    home_claim = st.text_area(
        "Scan deep information networks to determine accuracy and deployment feasibility:",
        placeholder="Type a future scenario or headline... (e.g., 'Autonomous AI networks will take control of local energy grids by 2029')",
        height=100,
        key="home_search_input"
    )
    
    if st.button("Execute Forecasting Search", use_container_width=True, key="home_search_btn"):
        execute_forecast(home_claim)
        
    st.markdown("---")
    
    # Structural visual dashboard grid metrics
    st.markdown('### 📊 Global Apocalypse Risk Metrics')
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="dashboard-card">
            <h4>🤖 AI Automation Risk</h4>
            <p class="metric-val">68.4%</p>
            <span style='color: #ff4b4b;'>▲ +2.1% this week</span>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="dashboard-card">
            <h4>📰 Media Factual Index</h4>
            <p class="metric-val">42.1%</p>
            <span style='color: #00e676;'>▼ -1.4% Deepfakes</span>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="dashboard-card">
            <h4>🛡️ System Stability</h4>
            <p class="metric-val">Optimal</p>
            <span style='color: #6c7a9c;'>All vectors scanning</span>
        </div>
        """, unsafe_allow_html=True)

# --- VIEW B: SYSTEM SETTINGS ---
elif menu_selection == "⚙️ System Settings":
    st.title("System Parameters Configuration")
    st.write("Adjust models, update credential layers, and maintain app deployment targets safely.")
    
    st.markdown('<div class="dashboard-card">', unsafe_allow_html=True)
    st.subheader("🔑 Security Credentials Token")
    
    user_key = st.text_input(
        "Google AI Studio API Key:", 
        value=st.session_state["api_key"], 
        type="password",
        placeholder="AIzaSy..."
    )
    
    st.subheader("⚙️ LLM Model Target Node")
    chosen_model = st.selectbox(
        "Select processing engine layout:",
        options=["gemini-2.5-flash", "gemini-2.5-pro"],
        index=0 if st.session_state["selected_model"] == "gemini-2.5-flash" else 1
    )
    
    if st.button("Save System Configuration"):
        st.session_state["api_key"] = user_key
        st.session_state["selected_model"] = chosen_model
        st.success("App configurations updated securely!")
    st.markdown('</div>', unsafe_allow_html=True)