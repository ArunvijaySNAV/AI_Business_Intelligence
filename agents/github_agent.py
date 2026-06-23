import os
from dotenv import load_dotenv
from app import user_input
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
    role='GitHub Intelligence Analyst',
    description='Searches GitHub to find repositories, code, and technical presence of a company.',
    backstory='You are an expert at mining GitHub for company intelligence. You identify tech stacks, active projects, contributor activity, and open source presence of any organization.',
    verbose=True,
    LLM=llm
)

github_task = Task(
    name='GitHub Company Research',
    description=f'Search GitHub for the company named {user_input}. Find their repositories, primary programming languages, star counts, recent activity, and any notable open source projects. Identify their tech stack from the code and repo descriptions.',
    expected_output='A structured summary containing: company GitHub handle (if found), list of top repositories with stars and language, identified tech stack, recent commit activity, and any notable open source contributions.'
)