import streamlit as st

import chatbot_backend as demo

st.title("Hi, This is Chatbot")


if 'memory' not in st.session_state:
    st.session_state.memory = demo.demo_memory()

    

if 'chat_history' not in st.session_state:
    st.session_state.chat_history=[]


for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])


input_text = st.chat_input("Chat with Ashok's bedrock")

if input_text:
    with st.chat_message("user"):
        st.markdown(input_text)


    st.session_state.chat_history.append({"role":"user", "text":input_text})


    chat_response = demo.demo_conversation(input_text=input_text, memory=st.session_state.memory)

    with st.chat_message("assistant"):
        st.mark_down(chat_response)
