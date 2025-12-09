# UniMatchr: Find Your Next Higher Ed Match ;)
## By: Stephanie Shin and Lika Davtian


# importing necessary libraries
import pandas as pd
import numpy as np
import matplotlib as plt
import streamlit as st


# Part 1 - Welcome Page

st.title("_UniMatchr_: Find Your Next Higher Ed Match ;)")
st.header("Welcome to ***UniMatchr***! Your next perfect match awaits you.")
st.subheader("We are so excited you are allowing us to accompany you on this journey of selecting the right higher education institution for you. :balloon:")
st.subheader("To get started, please click on the button below. We can't wait to show you what we have in store! Your potential matches are so excited to meet you. :heart:")
st.header("Are you ready? :sunglasses:")

# In order for this to work, we need to create multiple .py files according to the number of pages we want. 
# Then we can link each page, or separate files, with our button feature to switch between pages.
if st.button("Let's Start!"):
    st.switch_page("Desktop/py4e/5913_UniMatchr_pt3.py")