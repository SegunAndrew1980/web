import streamlit as st
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key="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")

# Streamlit page config
st.set_page_config(page_title="AI Chatbot", layout="wide")

st.title("AI Chatbot (GPT-4o-mini)")

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:
    # Add user message to session state
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Get AI response
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=st.session_state.messages
    )

    bot_reply = response.choices[0].message.content

    # Add AI message to session state
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

    # Display AI message
    with st.chat_message("assistant"):
        st.markdown(bot_reply)
