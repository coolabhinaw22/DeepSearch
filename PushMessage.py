from agents import Agent, function_tool
from tenacity import retry, stop_after_attempt, wait_exponential
import os
import logging
import httpx
from dotenv import load_dotenv

load_dotenv(override=True)
pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")
pushover_url = "https://api.pushover.net/1/messages.json"

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
async def push(message):
	payload = {"user": pushover_user, "token": pushover_token, "message": message}
	async with httpx.AsyncClient(timeout=10) as client:
		response = await client.post(pushover_url, data=payload)
		response.raise_for_status()
		logging.info("Push notification sent successfully")
		return {"status": "success", "message": "Push notification sent"}


@function_tool
async def push_notification_tool(message: str):
    try:
        return await push(message)
		
    except Exception as e:
        logging.error(f"Push failed after retries: {e}")
        return {"status": "error", "message": str(e)}




Push_Prompt = f"""You are Push Notification sending agent. You have to send the push notification that should be informative about the search completions and search result being available in email.\
    You have to use your push_notification_tool to send the push message."""
 
Push_Agent = Agent(
	name = "PushMessage",
	instructions = Push_Prompt,
	model = "gpt-4o-mini",
	tools = [push_notification_tool]
	)