from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel
from typing import List



conf = ConnectionConfig(
    MAIL_USERNAME = "md.faizan8998@gmail.com",
    MAIL_PASSWORD = "ppcd fyzh tlzv ikbb",
    MAIL_FROM = "md.faizan8998@gmail.com",
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.gmail.com",
    MAIL_FROM_NAME="GenAi",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = True
)

async def send_Email(emails: List[str], name:str):
    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Registration Successful</title>
</head>

<body style="margin:0;padding:0;background:#f4f7fb;font-family:Arial,Helvetica,sans-serif;">

<table width="100%" cellpadding="0" cellspacing="0" style="background:#f4f7fb;padding:40px 0;">
<tr>
<td align="center">

<table width="600" cellpadding="0" cellspacing="0"
style="background:#ffffff;border-radius:12px;overflow:hidden;box-shadow:0 5px 20px rgba(0,0,0,.08);">

<tr>
<td style="background:#2563eb;padding:30px;text-align:center;">
<h1 style="color:white;margin:0;">Todo App</h1>
</td>
</tr>

<tr>
<td style="padding:40px;">

<h2 style="margin-top:0;color:#222;">
🎉 Registration Successful
</h2>

<p style="font-size:16px;color:#555;line-height:28px;">
Hello {name},
</p>

<p style="font-size:16px;color:#555;line-height:28px;">
Thank you for creating your account with
<b>AI Task Management App</b>.
</p>

<p style="font-size:16px;color:#555;line-height:28px;">
Your registration has been completed successfully.
You can now login and start managing your tasks efficiently.
</p>

<div style="text-align:center;margin:35px 0;">
<a href="http://localhost:8000/docs"
style="
background:#2563eb;
color:white;
padding:14px 30px;
text-decoration:none;
border-radius:8px;
font-size:16px;
font-weight:bold;
display:inline-block;">
Open Todo App
</a>
</div>

<hr style="border:none;border-top:1px solid #eee;">



</td>
</tr>

<tr>
<td style="background:#f8fafc;padding:20px;text-align:center;font-size:13px;color:#777;">
© 2026 Todo App. All Rights Reserved.
</td>
</tr>

</table>

</td>
</tr>
</table>

</body>
</html>
 """

    message = MessageSchema(
        subject="Registraion Confirmation",
        recipients=emails,
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return{"Registration email sent successfully."}