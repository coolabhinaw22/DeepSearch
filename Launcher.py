#--------------------------------------------------------------------------------------------------------------------------------------------------------------------
# This project is created to perform Deep Research based on topic provided by user. It will use Models to perform search. Following concepts are used below:
# 1. OpenAI SDK and Agents.
# 2. Agents as Tools
# 3. Handsoff
# 4. Tenacity for retry
# 5. Google AIOSMTP for GMAIL Email functionality.
# 
# Approach:
# 1. Search Planner Agent: Plans the items to be searched based on use input.
# 2. Search Agent: Perform the real search
# 3. Report Agent: Generate a well polished report of 4-5 page from the search result.
# 4. Push Agent : Sends Push message about completion of search.
# 5. Email Agent : Send email with detailed report in proper formatting and HTML body for better readability.
# 6. Search Manager Agent - Manages the search using the above agent as tool and then Handsoff to Message Agent   
#     to send the message
# 7. Message Agent: That use tool to generate subject, and send Push message and then convert the details in html email body and send the email.
#--------------------------------------------------------------------------------------------------------------------------------------------------------------------

from agents import Agent, WebSearchTool, trace, Runner, gen_trace_id, function_tool, OpenAIChatCompletionsModel
from agents.model_settings import ModelSettings
from dotenv import load_dotenv
import asyncio
import requests
import os
from typing import Dict
from IPython.display import display, Markdown
import gradio as gr
from SearchManager import Search_Manager

load_dotenv(override=True)

async def launch_search(message,history=None):
	with trace("DeepSearch1"):
		result = await Runner.run(Search_Manager, message)

		return(f"Successfully Completed Sending research Email and Pushnotification.")
		

with gr.Blocks(
    theme=gr.themes.Default(primary_hue="sky"),
    css="""
        /* Gradient background for the whole app */
        .gradio-container {
            background: linear-gradient(to bottom right, #87CEEB, #ffffff);
        }

        #deep_heading,
        #deep_heading .prose,
        #deep_heading .gradio-markdown,
        #deep_heading .gr-box {
            height: auto !important;
            max-height: none !important;
            overflow: visible !important;
            overflow-x: hidden !important;
            box-sizing: border-box !important;
        }

        /* Make H1 wrap and fit the container */
        #deep_heading .prose h1 {
            color: orange !important;
            text-align: center !important;
            font-family: 'Arial Black', sans-serif !important;
            text-transform: uppercase !important;
            text-decoration: underline !important;
            white-space: normal !important;
            word-break: break-word !important;
            max-width: 100% !important;
            margin: 0.5rem 0 !important;
            line-height: 1.1 !important;
        }

        /* Style buttons */
        .gr-button {
            border-radius: 12px;
            font-weight: bold;
            background-color: #1E90FF !important;
            color: white !important;
            transition: 0.3s;
        }

        /* Button hover effect */
        .gr-button:hover {
            background-color: #4682B4 !important;
            transform: scale(1.05);
        }

        /* Target textbox by elem_id */
        #query_box textarea {
            border: 2px solid #1E90FF !important;
            border-radius: 8px !important;
            background-color: #f0f8ff !important;
            font-size: 16px !important;
        }

        #query_box label span{
            color: red !important;
            font-weight: bold !important;
        }
    """ 
) as ui:
    gr.Markdown("# Deep Research", elem_id="deep_heading")
    query_textbox = gr.Textbox(
        label="What topic would you like to research?",
        elem_id="query_box"   # 👈 unique ID for styling
    )
    run_button = gr.Button("Search", variant="primary")
	

	
    report = gr.Markdown(label="Report")
    
    run_button.click(fn=launch_search, inputs=query_textbox, outputs=report)
    query_textbox.submit(fn=launch_search, inputs=query_textbox, outputs=report)

ui.launch(inbrowser=True)