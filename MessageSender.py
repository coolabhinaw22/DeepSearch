from agents import Agent, function_tool
from EmailerAgent import Emailer_Agent
from SubjectWriter import subject_writer
from PushMessage import Push_Agent
import logging
import os
import httpx



tool4 = subject_writer.as_tool(tool_name = "SubjectCreator", tool_description = "Create a Subject Line")
tool5 = Emailer_Agent.as_tool(tool_name = "SendEmail", tool_description = "Send Email")
tool6 = Push_Agent.as_tool(tool_name = "SendPushMessage", tool_description = "Send Push Notification")

message_tool = [tool4, tool5, tool6]

Message_sender_prompt = f"""You are a Message Sender Agent. Your role includes sending the final search result to customer using Push Notification and Email. You will have to follow below steps.\
	1. Once you receive the search result from SearchManager you have to use your SubjectCreator tool to create a subject for the search result.\
	2. Then use the generated subject in the push notification and send a crips push notification to customer stating that the search result is generated for the searched topic.\
	3. Use your SendPushMessage tool to send the push message.\
	4. Use same subject for email and send the complete report as received from reporter_agent agent in the email by using your Emailer_Agent tool.\

	Note:  Send the complete message as received from Reporter_agent to Emailer_Agent without changing the message body. 
 	"""

Message_Sender = Agent(
	name = "Message_Sender",
	instructions = Message_sender_prompt,
	model = "gpt-4o-mini",
	tools = message_tool,
	)

handsoff = [Message_Sender]