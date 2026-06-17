from agents import Agent, function_tool
from SearchPlanner import Planner_Agent
from SearchAgent import search_agent
from ReportWriter import reporter_agent
from MessageSender import handsoff


tool1 = search_agent.as_tool(tool_name = "SearchTool", tool_description = "Perform Search")
tool2 = Planner_Agent.as_tool(tool_name = "SearchPlanner", tool_description = "Plan topics for search")
tool3 = reporter_agent.as_tool(tool_name = "GenerateReport", tool_description = "Create Final report")

Search_tool = [tool1, tool2, tool3]

Manager_Prompt = f"""You are an efficient search manager. You will be provided a topic to do a deep research. You will have to follow below steps.
	1. Use SearchPlanner tool to plan the search for the given topic.
	2. Use the reult of SearchPlanner tool as input for you SearchTool to perform deep research. You have to independently decide which search result to include in final report from all the results available.
	3. Remeber if the SearchPlanner or SearchTool result in a blank output, then you need to run the same tool once again having maximum re-run set to 1.
	4. After search result is generated you have to use your GenerateReport tools to write a report of the search outcome.
	5. Once the report is created you have to pass the complete report to "Message_Sender" agent and give handoff to "Message_Sender" agent to sent the report.
	Note: You have to be very accurate in generating the result using your tools. """

Search_Manager = Agent(
	name = "SearchManager",
	instructions = Manager_Prompt,
	model = "gpt-4o-mini",
	tools = Search_tool,
	handoffs = handsoff
	)