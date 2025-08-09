import streamlit as st
from streamlit import button

st.header("Contact Me")

with st.form(key="contact_form"):
    email = st.text_input("Your email address")
    message = st.text_area("Your message")
    submitted = st.form_submit_button("Submit")

if submitted:
    errors = []

    if not email.strip(): # email is blank
        errors.append("Email is required.")
    if not message.strip():
        errors.append("Message is required")
    if errors:
        for e in errors:
            st.error(e)