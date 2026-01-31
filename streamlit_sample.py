import streamlit as st
import pandas as pd 
import numpy as np

## Title of the application ##Important component

st.title("Welcome to Streamlit Class")
st.write("This is a simple text")

#Create a simple data frame 

df = pd.DataFrame({
    'First Column' : [1,2,3,4],
    'Seconf Column' : [10,20,30,40]
})

## Display the DataFrame
st.write("Here is the DataFrame")
st.write(df)

## Create a line chart

chart_data = pd.DataFrame(np.random.randn(20,3), columns=['a','b','c'])

st.line_chart(chart_data)