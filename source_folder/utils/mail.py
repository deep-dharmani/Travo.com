from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from typing import List
from source_folder.users.model import usermodel
from source_folder.template.email_template import load_email_template
import secrets
verification_code = str(secrets.randbelow(900000) + 100000)
conf = ConnectionConfig(
    MAIL_USERNAME = "deepshamdharmani@gmail.com",
    MAIL_PASSWORD = "bffi qufo wexa puzp",
    MAIL_FROM = "deepshamdharmani@gmail.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="Travo.com",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)
template=load_email_template()
async def simple_send(emails: List[str],name:str,verification_link:str,password:str):
    html = template.replace(
    "{{ name }}", name
).replace(
    "{{ verification_link }}", verification_link
).replace("{{ password }}",password)

    message = MessageSchema(
        subject="Travo-login_Email-verification",
        recipients=emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return {"msg":"mail has been sent successfully"}