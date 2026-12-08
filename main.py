import streamlit as st
import pandas as pd

st.title("Marks calculator")
st.text("Enter your marks out of hundred:")

col1,col2,col3,col4,col5=st.columns(5)

with col1:
    m1=st.number_input('Physics',min_value=0,max_value=100)
with col2:
    m2=st.number_input('Chemistry',min_value=0,max_value=100)
with col3:
    m3=st.number_input('Maths',min_value=0,max_value=100)
with col4:
    m4=st.number_input('English',min_value=0,max_value=100)
with col5:
    m5=st.number_input("Python",min_value=0,max_value=100)

s1,s2,s3,s4=st.columns(4)

total=m1+m2+m3+m4+m5
average=(m1+m2+m3+m4+m5)/5
percentage=(total/500)*100

if percentage>=90:
    grade='A1'
elif percentage>=80:
    grade='A2'
elif percentage>=70:
    grade='B1'
elif percentage>=60:
    grade='B2'
elif percentage>=50:
    grade='C1'
elif percentage>=40:
    grade='C2'
elif percentage>=30:
    grade='D'
else:
    grade='E'



s1.metric("Total",total)
s2.metric("Average",average)
s3.metric("Percentage",round(percentage,2))
s4.metric("Grade",grade)


subjects=['Physics','Chemistry','Maths','English','Python']
marks=[m1,m2,m3,m4,m5]

df=pd.DataFrame({"Subjects":pd.Categorical(subjects, categories=subjects, ordered=True),
                 "Marks":marks})

st.subheader("Marks per subject:")
st.bar_chart(df.set_index("Subjects"))