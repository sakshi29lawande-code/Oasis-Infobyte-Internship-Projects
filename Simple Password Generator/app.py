import streamlit as st
import random
import string
import pyperclip

st.title("🔐 Password Generator")

length = st.slider("Select password length", 6, 32, 12)

use_upper = st.checkbox("Include Uppercase Letters")
use_lower = st.checkbox("Include Lowercase Letters", value=True)
use_digits = st.checkbox("Include Numbers", value=True)
use_symbols = st.checkbox("Include Symbols")

characters = ""

if use_upper:
    characters += string.ascii_uppercase
if use_lower:
    characters += string.ascii_lowercase
if use_digits:
    characters += string.digits
if use_symbols:
    characters += string.punctuation

if st.button("Generate Password"):
    if characters == "":
        st.warning("Please select at least one option!")
    else:
        password = ''.join(random.choice(characters) for _ in range(length))
        st.success(password)

        if st.button("Copy to Clipboard"):
            pyperclip.copy(password)
            st.info("Copied!")