import streamlit as st
st.markdown(
            """<style>
    .stApp {
        background-image: url('https://img.freepik.com/free-photo/colourful-math-numbers-letters-frame-with-copy-space-top-view_23-2148416106.jpg?semt=ais_hybrid&w=740&q=80');
        background-size: cover;
        background-color:peachpuff;
        font-family: 'Georgia', serif;
        text-color: #333;
        text-align: center;
        }
        <style>
        """,
             unsafe_allow_html=True)  
st.set_page_config(page_title="Simple Calculator", layout="centered")
import streamlit as st
st.markdown(
    "<h1 style='color: blue;'>🧮 Simple Calculator</h1>",
    unsafe_allow_html=True
)
num1=st.number_input("Enter first number")
num2=st.number_input("Enter second number")
operation=st.selectbox("Select operation",["Add","Sub","Mul","Div"])
if st.button("Calulate"):
    if operation=="Add":
        result=num1+num2
        st.write("Result:",result)
    elif operation=="Sub":
        result=num1-num2
        st.write("Result:",result)
    elif operation=="Mul":
        result=num1*num2
        st.write("Result:",result)
    elif operation=="Div":
            result=num1/num2
            st.write("Result:",result)
    else:
            st.error("Invalid operation")