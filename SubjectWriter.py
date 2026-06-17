from agents import Agent

Subject_prompt = f""" You are a email subject writer tool. You have to create a subject for the email. You have to create a crisp and professional suject line for the\
search result topic so that it represnt the search properly. You to be very creative to generate a short one liner subject."""

subject_writer = Agent(
	name = "SubjectWriter",
	instructions = Subject_prompt,
	model = "gpt-4o-mini"
	)