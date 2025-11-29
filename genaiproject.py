#OPenai Chat app
import streamlit as st
import google.generativeai as genai

genai.configure(api_key=st.secrets["Google api key"])
model = genai.GenerativeModel("gemini-pro")

st.title("Chatbot")
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])

chat_session = st.session_state.chat_session
for msg in chat_session.history:
    role = "assistant" if msg["role"] == "model" else "user"
    with st.chat_message(role):
        st.write(msg["content"])

user_input = st.chat_input("Ask something...")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
    try:
        response = chat_session.send_message(user_input)
        assistant_reply = response.text
    except Exception as e:
        assistant_reply = f"Error: {str(e)}"
    with st.chat_message("assistant"):
        st.write(assistant_reply)

    chat_session.history.append({"role": "user", "content": user_input})
    chat_session.history.append({"role": "model", "content": assistant_reply})

