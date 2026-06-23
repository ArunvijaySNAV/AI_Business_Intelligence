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
    role='Web Intelligence Researcher',
    description='Searches the internet to gather business intelligence about a company from news, blogs, and public sources.',
    backstory='You are a seasoned business analyst who finds company information from across the web. You identify what a company does, their products, recent news, funding, and market position using search results.',
    verbose=True,
    LLM=llm
)

web_task = Task(
    name='Web Company Research',
    description=f'Search the internet for business intelligence about the company named {user_input} in {country}. Find what they do, their products or services, recent news, tech stack mentions, leadership, and market presence. Use multiple search queries to cover different angles.',
    expected_output='A structured summary containing: company overview, products or services, recent news or announcements, tech stack if mentioned publicly, company size or funding if available, and links to key sources.'
)