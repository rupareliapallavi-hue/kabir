import streamlit as st                                                          

st.set_page_config(
    page_title="Calculator")

st.title("Calculator")
No1=st.number_input("No1")
No2=st.number_input("No2")

if "ans" not in st.session_state:
    st.session_state.ans = 0

col1,col2,col3=st.columns(3)

with col1:
  if st.button("+"):
    st.session_state.ans=No1+No2

  if st.button("/"):
    if No2==0:
      st.session_state.ans=0
    else:
      st.session_state.ans=No1/No2

with col2:
   if st.button("%"):
    st.session_state.ans=No1%No2

   if st.button("-"):
    st.session_state.ans=No1-No2

with col3:
   if st.button("*"):
    st.session_state.ans=No1*No2

st.write("Ans",st.session_state.ans)
