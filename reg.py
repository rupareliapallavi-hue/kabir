import streamlit as st    
st.header("registration form ")

nm=st.text_input("name")
password=st.text_input("password",type="password")
add=st.text_area("address")
bdate=st.date_input("DOB")
email=st.text_input("Email")
age=st.number_input("age", max_value=30, min_value=18)
gender=st.radio("Gender",["Male","Female","other"])
hobby=st.multiselect("Hobby",["play","read","writing"])
lang=st.selectbox("Choose any one",["hindi","english","gujrati"])
agree=st.checkbox("I agree term & cond.")

if st.button("Submit"):
    st.success("suceessfully submited")