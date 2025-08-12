import streamlit as st
st.set_page_config(page_title="My Streamlit App", layout="wide")
st.title("Welcome to My Streamlit App")
text = st.text_area("Enter some text:")
if st.button("Analyze") and text.strip():
    st.write("You entered:")
    st.write(text)