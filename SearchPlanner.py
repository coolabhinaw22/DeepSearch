from agents import Agent, function_tool
from pydantic import BaseModel

list_item_number = 5

Planner_Instruction = f"""You are search planner agent. You have to list the item that needs to be searched for a given querry. The list of item should not exceed {list_item_number}.\
You have to very efficient in selecting the search items as it will decide the quality of the search result."""

class  WebSearchItem(BaseModel):
	context: str
	"You are reasoning why this search is important to query."

	query: str
	"The search term to use for the web search."
	
class  WebSearch(BaseModel):
	search: list[WebSearchItem]
	"A list of web searches to perform to best answer the query."

Planner_Agent = Agent(
	name = "PlannerAgent",
	instructions = Planner_Instruction,
	model = "gpt-4o-mini",
	output_type = WebSearch,
	)