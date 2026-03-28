import streamlit as st
st.title("this is my first app")
st.header("This is Header")
st.write("Welcome to Mrecw")
st.text("This is text")
st.success("this is success message")
name=st.text_input("enter your name")
if st.button("submit"):
    st.write("Hello",name)
age=st.number_input("enter your age:", min_value=1, max_value=100)
st.write("age:",age)
branch=st.selectbox("select any one option",["cse","ece","cs"])
st.write("branch")
skills=st.multiselect("select multiple option",["python","java"])
st.write("skills")
gender=st.radio("gender",["male","female","others"])
st.write("gender")
marks=st.slider("select marks",0,100)
st.write("marks")
date=st.date_input("date of birth")
st.write("date")
agree = st.checkbox("I Agree to terms and conditions")
if agree:
    st.write("You have agreed to the terms and conditions")
color = st.color_picker("Pick a color")
st.write("selected color:",color)
camera = st.camera_input("Take a picture")
if camera:
    st.image(camera)
else:
    st.write("No image captured")
import time
with st.spinner("Loading....."):
    time.sleep(5)
st.success("Data loaded successfully")

if st.button("Submit"):
    st.success("Form submitted successfully!")
    dark_mode = st.toggle("Enable dark mode")
    if dark_mode:
        st.write("Dark mode enabled")
    else:
        st.write("Dark mode disabled")

  
