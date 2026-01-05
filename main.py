import numpy
import streamlit as st


st.title("Grade Viewer")
grade = st.selectbox("Select your letter grade:",
                     ["A", "B", "C", "D", "F"]
                )
message = "You got " + grade + " grade"
st.write(message)