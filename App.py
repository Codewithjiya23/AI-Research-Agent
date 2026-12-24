"""Streamlit user interface. Streamlit Cloud runs this file."""
import os

# Must be set before CrewAI is imported
os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
os.environ["CREWAI_TRACING_ENABLED"] = "false"

import streamlit as st

from agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("AI Research Agent")
st.write("Enter a topic. The agent searches the web and writes a report.")

# The key comes from Streamlit secrets, never from the code
try:
    api_key = st.secrets["GROQ_API_KEY"]
except Exception:
    st.error("GROQ_API_KEY is missing. Add it in your app's Settings > Secrets.")
    st.stop()

topic = st.text_input("Research topic", placeholder="e.g. AI in healthcare")

if st.button("Write report", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        with st.spinner("Researching... this can take a minute or two."):
            try:
                st.session_state.report = run_research(topic.strip(), api_key)
            except Exception as error:
                st.session_state.pop("report", None)
                if "rate limit" in str(error).lower() or "429" in str(error):
                    st.error("Groq's free limit was reached. Wait a minute and try again.")
                else:
                    st.error(f"Something went wrong: {error}")

# session_state keeps the report on screen after you click Download
if "report" in st.session_state:
    st.markdown(st.session_state.report)
    st.download_button(
        "Download report",
        st.session_state.report,
        file_name="research_report.md",
        mime="text/markdown",
    )
