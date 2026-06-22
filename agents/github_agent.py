import os
from dotenv import load_dotenv
from LLM_definition import llm
from crewai import Task, Agent
from crewai_tools import GithubSearchTool

load_dotenv()

# tools
github_tool = GithubSearchTool(
    gh_token=os.getenv('GITHUB_TOKEN'),
    content_types=['code', 'repo']
)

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
    expected_output=''
)