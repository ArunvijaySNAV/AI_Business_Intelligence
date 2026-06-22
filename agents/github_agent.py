import requests
from github import Github, Auth
from crewai import Crew, Task, Agent
from crewai import LLM
from dotenv import load_dotenv


# Loading api credential from the .env files.
load_dotenv()

# definition of LLM --> gemini/gemini-2.5-flash
llm = LLM(model="gemini/gemini-2.5-flash",
          temperature=0.1)
