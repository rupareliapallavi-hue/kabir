import streamlit as st                    
st.title("GK Quiz")                                                                                
ques1=st.radio("Q1.Estimate the heat of the desert",["-44c","11c","198c","42c"])
ques2=st.radio("Q2.Which Article of the Constitution of India prescribes the procedure for the impeachment of the President?",["Article 52","Article 56","Article 61","Article 72"])
ques3=st.radio("Q3.The Ninth Schedule was added to the Constitution of India through which Constitutional Amendment Act?",["First Amendment Act 1951","Seventh Amendment Act 1956","Twenty-Fourth Amendment Act 1971","Forty-Second Amendment Act, 1976"])
ques4=st.radio("Q4.The Battle of Wandiwash (1760) was a decisive engagement fought between which two European powers in India?",["British and Portuguese","British and French","British and Dutch","French and Dutch"])
ques5=st.radio("Q5.Which river is known as the “Sorrow of Bihar”?",["Ganga","Kosi","Yamuna","Brahmaputra"])
ques6=st.radio("Q6.Which is the largest state in India by area?",["Uttar Pradesh","Rajasthan","Madhya Pradesh","Maharashtra"])
ques7=st.radio("Q7.Which continent has the highest number of countries?",["Africa","Europe","Asia","South America"])
ques8=st.radio("Q8.Which planet is known as the Red Planet?",["Venus","Mars","Jupiter","Saturn"])
ques9=st.radio("Q9.How many players are there in a cricket team?",["10","11","12","15"])
ques10=st.radio("Q10.Which is the smallest country in the world?",["Monaco","Vatican City","Nauru","Malta"])

marks=0
if st.button("submit"):
    if ques1=="42c":
        marks=marks+1
    if ques2=="Article 61":
        marks=marks+1
    if ques3=="First Amendment Act 1951":
        marks=marks+1
    if ques4=="British and French":
        marks=marks+1
    if ques5=="Kosi":
        marks=marks+1
    if ques6=="Rajasthan":
        marks=marks+1
    if ques7=="Africa":
        marks=marks+1
    if ques8=="Mars":
        marks=marks+1
    if ques9=="11":
        marks=marks+1
    if ques10=="Vatican City":
         marks=marks+1    

    if marks>=7:
        st.success("great job done")
        st.write("score",marks)
        st.balloons()
        st.balloons()                                            
        st.balloons()
        st.balloons()
        st.balloons()
        st.balloons()   
        st.balloons()
        st.balloons()  
        st.balloons()
        st.balloons()

    elif marks<7 and marks>=5:
        st.warning("try rechecking after completing")
        st.write(marks)
        st.balloons()  
        st.balloons()

    elif marks<5 and marks>=3:
        st.info("avg......there is room for improvment")
        st.write(marks)

    else:
        st.error("you failed ")
        st.write(marks)
