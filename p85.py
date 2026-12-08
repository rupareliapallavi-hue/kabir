import streamlit as st           
st.header("Enquiry Form")                               
name=st.text_input("Name")
email=st.text_input("Email")
date=st.date_input("Date")
number=st.text_input("Mob. Number🖁")
branch=st.radio("Branch",["University Road","Mota Mova","Yagnik Road"])
query=st.text_area("Query")
city=st.selectbox("City",["RAJ","AHEM"])
course=st.multiselect("Course",["Python","C","C++"])
agree=st.checkbox("I agree")

if st.button("Submit EF"):
    st.snow()
