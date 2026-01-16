import os
import smtplib
import sys
from email.message import EmailMessage
from dotenv import load_dotenv

from mcp.server.fastmcp import FastMCP

load_dotenv()

EMAIL = os.getenv("EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")

print("🚀 Email MCP (Python) started", file=sys.stderr)

mcp = FastMCP("email-mcp-python")

@mcp.tool(description="Send an email using SMTP")
def send_email(to: str, subject: str, body: str) -> str:
    msg = EmailMessage()
    msg["From"] = EMAIL
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL, APP_PASSWORD)
        smtp.send_message(msg)

    return "✅ Email sent successfully"

if __name__ == "__main__":
    mcp.run()
