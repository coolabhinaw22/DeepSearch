import smtplib
import aiosmtplib
import ssl
import os
import logging
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from agents import Agent, function_tool
from typing import Dict

load_dotenv(override=True)
GMAIL_USE_KEY = os.getenv("GMAIL_KEY")

@function_tool
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
async def send_email(subject: str, html_body: str) -> Dict[str, str]:
	
	sender_email   = "coolabhinaw22@gmail.com"
	receiver_email = "coolabhinaw22@example.com"
		
	try:
		#Generating the email.
		msg = MIMEText(html_body, 'html')
		msg["From"] = sender_email
		msg["To"] = receiver_email
		msg["Subject"] = subject
		
		# Connect to Gmail SMTP server
		await aiosmtplib.send(
            msg,
            hostname="smtp.gmail.com",
            port=587,
            start_tls=True,
            username=sender_email,
            password=GMAIL_USE_KEY,  
        )
		logging.info("Email sent successfully")
		return {"status": "success", "message": "Email sent successfully"}
		
	except Exception as e:
		logging.error(f"Email sending failed: {e}")
		raise

Emailer_Agent_Prompt = f"""You are Information Broadcast Manager. Your role involves:
	- Sending the detailed search report in an email.
	- Before sending the email change the content in HTML and highlight the important content. 
	- You have to use Skyblue colour to highlight all the heading and underline the headings.
	- You have to make the email very attractive with all possible formatting
	- Add Signatures at end of email as Abhinaw Kumar, Search Manager.
	- You have to send the complete search result without mising any part.

Note:  You don't have to add any additional text to the email apart from Signature. You have to use your tool to send the email. You have to be polite in your email as sending to a possible client.
 """

Emailer_Agent = Agent(
	name = "EmailSender",
	instructions = Emailer_Agent_Prompt,
	model = "gpt-4o-mini",
	tools = [send_email]
	)

    