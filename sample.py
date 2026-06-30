import streamlit as st
import random

a=random.choice(['asha','dev','kaams'])
user=st.text_input("Enter your name")

if st.button("login"):
    if a==user:
        st.write("Your login successfull")
        st.balloons()
    else:
        st.write("Don't worry try agrain")
        st.snow()