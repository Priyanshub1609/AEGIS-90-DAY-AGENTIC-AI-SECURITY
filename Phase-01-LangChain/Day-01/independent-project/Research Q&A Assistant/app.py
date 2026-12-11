
import os

import streamlit as st
from dotenv import load_dotenv

# Load local environment variables
load_dotenv()

# Make Streamlit Cloud secrets available to the research engine
if not os.getenv("GOOGLE_API_KEY"):
    try:
        os.environ["GOOGLE_API_KEY"] = st.secrets["GOOGLE_API_KEY"]
    except Exception:
        pass

from research_engine import get_research_answer


st.set_page_config(
    page_title="AEGIS Research Assistant",
    page_icon="🔬",
    layout="centered"
)

st.title("🔬 AEGIS Research Assistant")
st.caption("Your AI-powered research companion")

st.info(
    "Ask a research question and AEGIS will generate "
    "a structured answer using Google Gemini."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept a new question
question = st.chat_input("What would you like to research?")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("AEGIS is researching..."):
            try:
                answer = get_research_answer(question)
                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception:
                st.error(
                    "AEGIS could not generate an answer. "
                    "Please check the API configuration and try again."
                )

if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()

st.divider()
st.caption("AEGIS Research Assistant | Powered by LangChain and Gemini")
st.caption("AI-generated answers may contain errors. Verify important information.")
