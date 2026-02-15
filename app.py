import streamlit as st
import google.generativeai as genai
import google.api_core.exceptions
import os
import time
from dotenv import load_dotenv
from database import init_db, save_analysis, get_history

# 1. SETUP & CONFIG
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
init_db()

st.set_page_config(page_title="AI Career Gap Agent", page_icon="🤖", layout="centered")

# 2. THE IMPROVED AI LOGIC
def call_gemini_agent(target_role, current_skills):
    """Handles the AI generation with a specific Persona and Error Handling."""
    genai.configure(api_key=api_key)
    # Using the current 2026 stable model
    model = genai.GenerativeModel('gemini-2.0-flash')
    
    # Professional System Prompting
    prompt = f"""
    You are a Senior Technical Career Coach. 
    Analyze the gap between the user's current skills and the industry standards for a {target_role}.
    
    User Skills: {current_skills}
    
    Provide the response in this exact Markdown format:
    ## 🚩 Gap Analysis
    (List missing technical and soft skills)
    
    ## 📅 4-Week Roadmap
    (Step-by-step weekly plan)
    
    ## 🛠️ Recommended Projects
    (3 specific projects to build to prove these skills)
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except google.api_core.exceptions.ResourceExhausted:
        return "QUOTA_ERROR"
    except Exception as e:
        return f"ERROR: {str(e)}"

# 3. UI LAYOUT
st.title("🤖 AI Skill Gap Analysis Agent")
st.markdown("---")

col1, col2 = st.columns(2)
with col1:
    role = st.text_input("🎯 Target Tech Role", placeholder="e.g. Backend Developer")
with col2:
    skills = st.text_input("💻 Current Skills", placeholder="e.g. Python, SQL")

if st.button("Generate My Roadmap", type="primary", use_container_width=True):
    if not api_key:
        st.error("API Key missing! Please add it to your .env file.")
    elif not role or not skills:
        st.warning("Please enter both a role and your current skills.")
    else:
        with st.spinner("🧠 Agent is analyzing market data..."):
            result = call_gemini_agent(role, skills)
            
            if result == "QUOTA_ERROR":
                st.error("⚠️ **Quota Reached:** The Free Tier limit was hit.")
                st.info("Please wait 60 seconds for the 'Requests Per Minute' to reset and try again.")
            elif result.startswith("ERROR:"):
                st.error(result)
            else:
                st.success("Analysis Complete!")
                st.markdown(result)
                save_analysis(role, skills, result)

# 4. HISTORY SECTION
st.markdown("---")
with st.expander("📂 View Previous Analyses"):
    history_df = get_history()
    if not history_df.empty:
        st.dataframe(history_df, use_container_width=True)
    else:
        st.write("No history found yet. Start your first analysis!")