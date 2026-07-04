import streamlit as st
import pandas as pd
from chatbot import get_response

st.set_page_config(
    page_title="Customer Support Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.markdown(
    """
    <h1 style='text-align: center;'>🤖 Customer Support Chatbot</h1>
    <p style='text-align: center; color: gray;'>
    Fully AI-powered, dynamic customer support assistant
    </p>
    """,
    unsafe_allow_html=True
)

st.markdown("""
<style>
.user-msg {
    background-color: #4CAF50;
    color: white;
    padding: 10px;
    border-radius: 10px;
    margin: 6px 0;
}
.bot-msg {
    background-color: #2C2F33;
    color: white;
    padding: 10px;
    border-radius: 10px;
    margin: 6px 0;
}
</style>
""", unsafe_allow_html=True)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input(
    "Type your message",
    placeholder="Ask anything about orders, refunds, delivery..."
)

col1, col2 = st.columns([1, 1])

with col1:
    send_clicked = st.button("Send")

with col2:
    clear_clicked = st.button("🧹 Clear Chat")

if clear_clicked:
    st.session_state.chat_history = []
    st.rerun()

if send_clicked and user_input:
    with st.spinner("Bot is typing..."):
        bot_response = get_response(user_input, st.session_state.chat_history)

    st.session_state.chat_history.append({
        "user": user_input,
        "bot": bot_response
    })

for chat in st.session_state.chat_history:
    st.markdown(
        f"<div class='user-msg'><b>You:</b> {chat['user']}</div>",
        unsafe_allow_html=True
    )
    st.markdown(
        f"<div class='bot-msg'><b>Bot:</b> {chat['bot']}</div>",
        unsafe_allow_html=True
    )

if st.session_state.chat_history:
    df = pd.DataFrame(st.session_state.chat_history)
    st.download_button(
        "📥 Download Chat History",
        df.to_csv(index=False),
        "chat_history.csv",
        "text/csv"
    )
