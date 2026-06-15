import smtplib
from email.mime.text import MIMEText

SENDER_EMAIL = "seemamaglinsampath@gmail.com"
RECEIVER_EMAIL = "maglin2323@gmail.com"
APP_PASSWORD = "ppsf puqr snnv zirq"

with open("output/claude_response.txt", "r") as file:
    email_body = file.read()

message = MIMEText(email_body)
message["Subject"] = "Requirement Analysis Summary"
message["From"] = SENDER_EMAIL
message["To"] = RECEIVER_EMAIL

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(SENDER_EMAIL, APP_PASSWORD)
    server.send_message(message)

print("Email sent successfully")