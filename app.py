import streamlit as st
# create a simple Streamlit app
st.title("Hello, Streamlit!")
st.write("This is a simple Streamlit app.")
st.write("You can add more components here, such as charts, images, and more.") 
# add a button to the app
if st.button("Click me"):
    st.write("Button clicked!")