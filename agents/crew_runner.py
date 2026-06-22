from crewai import Crew
from web_agent import search_tool, web_agent, web_task
from github_agent import github_tool, github_task, github_agent

crew = Crew(
    agents=[web_agent, github_agent],
    tools=[search_tool, github_tool],
    tasks=[web_task, github_task]
)

crew.kickoff()