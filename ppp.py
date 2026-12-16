import streamlit as st                                                         
st.title("Area Calculator")

st.header("Cirle Area")
radius=st.number_input("Radius",min_value=0)
if st.button("Circle"):
    a=3.14159265*radius*radius
    st.write("Ans:",a)

st.header("Rectangle Area")
length=st.number_input("Length",min_value=0)
width=st.number_input("Width",min_value=0)
if st.button("Rectangle"):
    ar=length*width
    st.write("Ans:",ar)


