import streamlit as st                                                           
st.title("Quiz")
ques1=st.radio("Q1   3*4-3=",["9","6","2","8"])
ques2=st.radio("Q2   4-5*7=",["-2","-7","-8","-31"])
ques3=st.radio("Q3   1*3-1=",["5","4","8","2"])
ques4=st.radio("Q4   9+7-7=",["5","9","4","7"])
ques5=st.radio("Q5   7+2-4=",["7","3","8","5"])
ques6=st.radio("Q6   3+3+3=",["6","9","4","8"])
ques7=st.radio("Q7   2+3-1=",["0","3","4","2"])
ques8=st.radio("Q8   6*2-9=",["4","8","3","6"])
ques9=st.radio("Q9   8+9-9=",["3","8","7","3"])
ques10=st.radio("Q10 7+7-9=",["1","4","5","9"])
marks=0
if st.button("submit"):
    if ques1=="9":
        marks=marks+1
    if ques2=="-31":
        marks=marks+1 
    if ques3=="2":
        marks=marks+1
    if ques4=="9":
        marks=marks+1
    if ques5=="5":
        marks=marks+1
    if ques6=="9":
        marks=marks+1
    if ques7=="4":
        marks=marks+1
    if ques8=="3":
        marks=marks+1
    if ques9=="8":
        marks=marks+1
    if ques10=="5":
        marks=marks+1
    if marks>=7:
        st.success("great job  ")
        st.write("score",marks)
        st.balloons()
        st.balloons()
        st.balloons()
        st.balloons()
        st.balloons()
        st.balloons()
        st.balloons()
    elif marks<7 and marks>=5:
        st.warning("good job")
        st.write(marks)
    elif marks<5 and marks>=3:
        st.info("avg ")
        st.write(marks)
    else:
        st.error("you failed ")
        st.write(marks)
                           