import streamlit as st
from teacher_db import all_logs

st.title("👨‍🏫 Teacher Dashboard")

for l in all_logs():
    st.write(f"👧 {l['name']}")
    st.write(f"❓ {l['question']}")
    st.write("---")
