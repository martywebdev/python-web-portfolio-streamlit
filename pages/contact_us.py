import streamlit as st
import re
from send_email import send_email

st.header("Contact Me")

# Disable the submit button after it is clicked
def disable():
    pass
    # st.session_state.disabled = True

# Initialize disabled for form_submit_button to False
# if "disabled" not in st.session_state:
#     st.session_state.disabled = False

with st.form(key="contact_form"):
    email = st.text_input("Your email address", key="email")
    message = st.text_area("Your message", key='message')
    submitted = st.form_submit_button(
        "Submit",
       # on_click=disable, disabled=st.session_state.disabled
    )

if submitted:
    errors = []

    if not email.strip():
        errors.append("Email is required.")
    elif not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        errors.append("Invalid email address.")

    if not message.strip():
        errors.append("Message is required")

    if errors:
        for e in errors:
            st.error(e)


    if not errors:
        subject = "Subject: Contact Form\n"
        full_message = f"{subject}\n{message}\n\nFrom: {email}"
        send_email(full_message)
        st.success("Your message has been sent!")

# st.write(st.session_state)