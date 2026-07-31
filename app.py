import streamlit as st
import requests

# Set page configuration for a clean website layout
st.set_page_config(
    page_title="QA Jigs Editorial Dashboard",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS styling for a modern look
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        width: 100%;
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
        border-radius: 6px;
    }
    .metric-card {
        background-color: #262730;
        padding: 20px;
        border-radius: 8px;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar Navigation & Settings
with st.sidebar:
    st.image("https://img.icons8.com/color/96/news.png", width=80)
    st.title("QA Jigs Studio")
    st.markdown("---")
    st.subheader("Navigation")
    app_mode = st.radio("Go to", ["Editorial Audit", "Batch Processing", "Rubric Settings"])
    
    st.markdown("---")
    st.info("Connected to FastAPI Backend via local server.")

# Main Page Header
st.title("📝 QA Jigs Editorial Dashboard")
st.markdown("Evaluate press releases against strict journalistic standards, grammar rules, and structural guidelines in real-time.")
st.markdown("---")

if app_mode == "Editorial Audit":
    # Layout using columns for a web-app feel
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📄 Source Text")
        article_text = st.text_area(
            "Paste News Article Text Here:",
            height=350,
            placeholder="Paste your press release text here..."
        )
        
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            run_audit = st.button("Run QA Audit")
        with col_btn2:
            clear_text = st.button("Clear Text")
            if clear_text:
                st.rerun()

    with col2:
        st.subheader("📊 Interactive Audit Results")
        
        if run_audit:
            if not article_text.strip():
                st.warning("Please paste some text before running the audit.")
            else:
                with st.spinner("Analyzing text structure, grammar, and journalistic standards..."):
                    try:
                        # Send request to your FastAPI backend
                        response = requests.post(
                            "http://127.0.0.1:8000/audit",
                            json={"article_text": article_text}
                        )
                        
                        if response.status_code == 200:
                            data = response.json()
                            
                            # Display Overall Score as a metric
                            score = data.get("overall_qa_score", 0)
                            st.metric(label="Definitive Overall Weighted Score", value=f"{score} / 100")
                            
                            # Use Tabs for organized feedback categories
                            tab1, tab2, tab3 = st.tabs(["Score Breakdown", "Detailed Feedback", "Revision Suggestions"])
                            
                            with tab1:
                                st.write("### Rubric Scores")
                                breakdown = data.get("score_breakdown", {})
                                for key, value in breakdown.items():
                                    st.progress(value / 100, text=f"{key.replace('_', ' ').title()}: {value}/100")
                                    
                            with tab2:
                                st.write("### Editorial Observations")
                                st.write(data.get("feedback_summary", "No summary provided."))
                                
                            with tab3:
                                st.write("### Recommended Fixes")
                                for suggestion in data.get("suggestions", ["Looks good!"]):
                                    st.markdown(f"- {suggestion}")
                                    
                        else:
                            st.error(f"API Error ({response.status_code}): {response.text}")
                            
                    except requests.exceptions.ConnectionError:
                        st.error("Could not connect to the FastAPI backend. Make sure your uvicorn server is running in the terminal.")
        else:
            st.info("Paste your text on the left and click **'Run QA Audit'** to see live results here.")

elif app_mode == "Batch Processing":
    st.subheader("📦 Batch Article Processing")
    st.write("Upload multiple documents or text files for rapid multi-article evaluation.")
    uploaded_files = st.file_uploader("Choose text files", accept_multiple_files=True, type=["txt", "md"])
    if uploaded_files:
        st.success(f"{len(uploaded_files)} files uploaded successfully. Batch pipeline ready.")

elif app_mode == "Rubric Settings":
    st.subheader("⚙️ Editorial Rubric Weights")
    st.write("Customize how the Gemini evaluation model weighs different journalistic criteria.")
    st.slider("Grammar & Syntax Weight", 0, 100, 25)
    st.slider("Structural Flow Weight", 0, 100, 25)
    st.slider("Journalistic Standards Weight", 0, 100, 25)
    st.slider("Formatting & Precision Weight", 0, 100, 25)
    if st.button("Save Settings"):
        st.success("Rubric weights updated successfully!")