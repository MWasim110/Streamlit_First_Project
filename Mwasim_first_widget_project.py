## Muhammad Wasim _ Assignment # 07 
## Streamlit Portal with 6 different components.


import streamlit as st
import pandas as pd 
import numpy as np

##

st.title("Welcome to WasNab Solutions AI course")
st.write(" Have a good day!      #Note  This is a simple text.")
name = st.text_input("Enter your full name:")
if name:
    st.write(f"Hello, {name} !!! Welcome to our AI Course")

age = st.slider("Select your Age:",0,100,25)

st.write(f"{name},Do remember that Your Age is {age}.")

option = ["Male", "Female", "Prefer not to say"]
choice = st.selectbox("Select your gender:", option)

st.text_input("Enter your Email Address:")
st.text_input("Enter your Phone Number:")
st.text_input("Create strong Password:")
options = ["Advanced Python", "Data Analytics", "Data Science & AI", "Generative AI Mastery", "Humanoid Robotics"]
choice = st.selectbox("Please choose your course:", options)
upload_file = st.file_uploader("Please upload your photo or Avatar:", type ="jpg" or "png")
st.button("Please Register!")


#Create a simple data frame 

df = pd.DataFrame({
    'First Column' : [1,2,3,4,5,6,7],
    'Seconf Column' : [5,10,15,20,25,30,35]
})

## Display the DataFrame
st.write("Here is the DataFrame")
st.write(df)

## Create a line chart

chart_data = pd.DataFrame(np.random.randn(20,3), columns=['a','b','c'])

st.line_chart(chart_data)
st.bar_chart(chart_data)
st.area_chart(chart_data)
st.scatter_chart(chart_data)

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

