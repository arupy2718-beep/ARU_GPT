import streamlit as st
from brain import aru_reply
from pdf_chat import read_pdf
from voice import listen, speak

st.title("🤖 Aru’s GPT 😄")
st.write("I am your friendly learning buddy 🌈")

pdf = st.file_uploader("Upload PDF", type="pdf")
if pdf:
    pdf_text = read_pdf(pdf)

text = st.text_input("Type here")

if st.button("Ask"):
    if pdf:
        text = f"{pdf_text}\nQuestion:{text}"
    ans = aru_reply(text)
    st.success(ans)
    speak(ans)

if st.button("🎙️ Talk"):
    speech = listen()
    st.info(speech)
    ans = aru_reply(speech)
    st.success(ans)
    speak(ans)
