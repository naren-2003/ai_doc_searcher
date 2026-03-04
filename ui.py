import streamlit as st
from query import ask_question

st.title("AI Google Docs Assistant")

question = st.text_input("Enter your question:")

if st.button("Ask"):

    with st.spinner("Thinking..."):
        result = ask_question(question)

    st.subheader("Answer")
    st.write(result["answer"])

    st.subheader("Source")

    for s in result["sources"]:
        st.write("-", s)