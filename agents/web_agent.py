from crewai import Agent, Task, Crew
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
from app import user_input, country, n_result_search


# Tools agent need to be used.
# Searching website for most wanted links to scrape.
search_tool = SerperDevTool(
    country=country,
    n_results=n_result_search
)

# Creating the webscraper for the scraping the web.
scrape_tool = ScrapeWebsiteTool(website_url=)
