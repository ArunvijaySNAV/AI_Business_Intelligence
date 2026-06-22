import requests
from github import Github, Auth
from LLM_definition import llm
from crewai import Crew, Task, Agent, tools

# Agent that supports GitHub agent.
github_agent = Agent(
    role='',
    description='',
    backstory='',
    verbose=True,
    LLM=llm
)

github_task = Task(
    name='',
    description='',
    agent=github_agent,
    verbose=True
)