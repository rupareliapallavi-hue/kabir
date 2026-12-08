import streamlit as st                                          
st.title("REGISTRATION")
fnm=st.text_input("First name")
lnm=st.text_input("Last name")
email=st.text_input("Email")
password=st.text_input("Password",type="password")
conformpassword=st.text_input("Confirm password",type="password")

if st.button("Register"):
    st.snow()