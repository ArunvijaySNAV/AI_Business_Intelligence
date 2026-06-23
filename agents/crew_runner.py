from crewai import Crew, Agent, Task
from web_agent import web_agent, web_task
from github_agent import github_task, github_agent
from typing import Type
from fpdf import FPDF
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from LLM_definition import llm


class PdfGeneratorInput(BaseModel):
    summarize_text: str = Field(description='summarized text form the AI')

class PdfGeneratorTool(BaseTool):
    name: str = 'PDF Report Generator'
    description: str = ('Generates a formatted PDF file from the final summarized business intelligence report text. '
                        'Call this tool once the full report is ready.')
    args_schema: Type[BaseModel] = PdfGeneratorInput

    def _run(self, summarize_text: str) -> str:
        pdf = FPDF(orientation='P', unit='mm', format='A4')
        pdf.add_page()
        pdf.set_font('Helvetica', size=12)
        pdf.multi_cell(0, 10, summarize_text)
        pdf.output('report.pdf')
        return 'PDF successfully saved as report.pdf'

pdf_tool = PdfGeneratorTool()

report_agent = Agent(
    role='Business Intelligence Report Writer',
    description='Combines research from GitHub and web sources into a clean, professional BI report and generates a PDF.',
    backstory='You are a professional business analyst who takes raw research data and writes clear, structured intelligence '
              'reports for decision makers. You always produce well-formatted, concise reports.',
    verbose=True,
    tools=[pdf_tool],
    llm=llm
)

report_task = Task(
    name='Generate BI Report',
    description='Using the outputs from the GitHub research and web research tasks, write a complete business intelligence report. '
                'Structure it with sections: Company Overview, Tech Stack, GitHub Presence, Recent News, and Key Insights. '
                'Then call the PDF Generator Tool to save it as a PDF.',
    expected_output='A confirmation that the PDF report has been saved, along with the full report text used to generate it.',
    agent=report_agent,
    context=[web_task, github_task]
)

crew = Crew(
    agents=[web_agent, github_agent, report_agent],
    tasks=[web_task, github_task, report_task],
    verbose=True
)

crew.kickoff()