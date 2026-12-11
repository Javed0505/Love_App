import streamlit as st

st.title("Enter Your Name ❤️")

name = st.text_input("Enter the name:")

if st.button("Execute"):
    if name == "Fahmiya":
        st.success("❤️ Javed love you always ❤️")
    else:
        st.error("Javed not love that girl")