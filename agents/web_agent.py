from crewai import Agent, Task
from crewai_tools import SerperDevTool
from agents.LLM_definition import llm
from app import user_input, country, n_result_search


# Tools agent need to be used.
# Searching website for most wanted links to scrape.
search_tool = SerperDevTool(
    country=country,
    n_results=n_result_search
)

# agent
web_agent = Agent(
    role='',
    description='',
    backstory='',
    verbose=True,
    LLM = llm
)

# Task
web_task = Task(
    name='',
    description='',
    expected_output=''
)