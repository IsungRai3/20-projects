from email.message import EmailMessage
from app2 import password
import ssl
import smtplib

email_sender = 'raiisung9@gmail.com'
email_password = password 

email_recevier = '' #Temporary mail

subject = 'Hello ! Guten tag!!'
body = """
Hallo! Mein Name ist isung. 
Danke!
"""

em = EmailMessage()
em['From'] = email_sender
em['To'] = email_recevier
em['subject'] = subject
em.set_content(body)

context = ssl.create_default_context()

with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
    smtp.login(email_sender, email_password)
    smtp.sendmail(email_sender, email_recevier, em.as_string())