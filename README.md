# AI Research Agent

A single CrewAI agent that searches the web and writes a report.
Built with Streamlit, Groq (`openai/gpt-oss-120b`) and ddgs.

## Deploy
1. Get a free key at https://console.groq.com/keys
2. On https://share.streamlit.io create an app from this repo, main file `app.py`.
3. In Advanced settings choose Python 3.12 and add this secret:

       GROQ_API_KEY = "your_key_here"
