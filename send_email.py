from dotenv import  load_dotenv
import os, smtplib, ssl


def send_email(message):
    host = "smtp.gmail.com"
    port = 465
    load_dotenv()
    password = os.getenv("EMAIL_PASSWORD")
    email = os.getenv("EMAIL")
    receiver = os.getenv("EMAIL")
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(email, password)
        server.sendmail(email, receiver, message)

