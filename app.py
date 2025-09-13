import streamlit as st
from chatbot import chat_with_ai
from summarizer import summarize_text

st.set_page_config(page_title="AI Chatbot + Summarizer", layout="wide")

st.title("🤖 AI Chatbot + 📑 Text Summarizer")

choice = st.sidebar.selectbox("Choose Feature", ["Chatbot", "Summarizer"])

if "history" not in st.session_state:
    st.session_state.history = []

if choice == "Chatbot":
    st.header("💬 Chat with AI")
    user_input = st.text_input("Type your message:")
    if st.button("Send") and user_input:
        response = chat_with_ai(user_input, st.session_state.history)
        st.session_state.history.append((user_input, response))
    
    for u, r in st.session_state.history:
        st.markdown(f"**You:** {u}")
        st.markdown(f"**AI:** {r}")

elif choice == "Summarizer":
    st.header("📑 Summarize Text")
    text = st.text_area("Paste text to summarize:")
    if st.button("Summarize") and text.strip():
        summary = summarize_text(text)
        st.subheader("Summary")
        st.write(summary)
