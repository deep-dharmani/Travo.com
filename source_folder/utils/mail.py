from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from typing import List
from source_folder.users.model import usermodel
from template.email_template import load_email_template,load_code_template
import secrets
verification_code = str(secrets.randbelow(900000) + 100000)
from source_folder.utils.settings import final_setting

conf = ConnectionConfig(
    MAIL_USERNAME=final_setting.MAIL_USERNAME,
    MAIL_PASSWORD=final_setting.MAIL_PASSWORD,
    MAIL_FROM=final_setting.MAIL_FROM,
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_FROM_NAME="Travo.com",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
)
template=load_email_template()
template_2=load_code_template()
async def simple_send(emails: List[str],name:str,verification_code:str):
    html = template.replace(
    "{{ name }}", name
).replace(
    "{{ code }}", verification_code
)

    message = MessageSchema(
        subject="Travo-login_Email-verification",
        recipients=emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return {"msg":"mail has been sent successfully"}

async def code_send(emails: List[str],name:str,verification_code:str):
    html = template_2.replace(
    "{{ name }}", name
).replace(
    "{{ code }}", verification_code
)

    message = MessageSchema(
        subject="Travo-login_Email-verification",
        recipients=emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return {"msg":"mail has been sent successfully"}