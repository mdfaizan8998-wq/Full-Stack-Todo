from fastapi_mail import ConnectionConfig, FastMail, MessageSchema, MessageType, NameEmail

from typing import List
from src.users.schemas import RegisteredSchema 



conf = ConnectionConfig(
    MAIL_USERNAME ="md.faizan8998@gmail.com",
    MAIL_PASSWORD = "ppcd fyzh tlzv ikbb",
    MAIL_FROM = "test@email.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME = "GenAiTech",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)

async def send_email(emails : List[str], otp : str, fullname : str):
     html = f"""<!DOCTYPE html>
<html>
<head>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 0;
            padding: 20px;
        }}

        .container {{
            max-width: 600px;
            margin: auto;
            background: #ffffff;
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}

        .header {{
            text-align: center;
            color: #2563eb;
            font-size: 28px;
            font-weight: bold;
            margin-bottom: 20px;
        }}

        .otp {{
            background: #2563eb;
            color: white;
            font-size: 30px;
            font-weight: bold;
            text-align: center;
            padding: 15px;
            border-radius: 8px;
            letter-spacing: 6px;
            margin: 25px 0;
        }}

        .footer {{
            margin-top: 30px;
            color: #777;
            font-size: 13px;
            text-align: center;
            border-top: 1px solid #ddd;
            padding-top: 15px;
        }}
    </style>
</head>

<body>
    <div class="container">

        <div class="header">
            ✅ AI Task Management App
        </div>

        <h2>Hello,{fullname},</h2>

        <p>
            Thank you for registering with <strong>Todo App</strong>.
            Please use the verification code below to complete your email verification.
        </p>

        <div class="otp">
            {otp}
        </div>

        <p>
            This OTP is valid for <strong>10 minutes</strong>.
        </p>

        <p>
            If you did not request this verification, you can safely ignore this email.
        </p>

        <div class="footer">
            Regards,<br>
            <strong>Todo App Team</strong><br><br>

            This is an automated email. Please do not reply.
        </div>

    </div>
</body>
</html> """
     

     message = MessageSchema(
          subject="Registration Confirmation - GenAI Task Management App",
          recipients=emails,
          body=html,
          subtype=MessageType.html
     )

     fm = FastMail(conf)
     await fm.send_message(message)
     return {"message": "OTP Have been send on registraion Email."}