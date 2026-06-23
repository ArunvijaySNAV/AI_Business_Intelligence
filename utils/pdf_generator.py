from typing import Type
from fpdf import FPDF
from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class PdfGeneratorInput(BaseModel):
    summarize_text: str = Field(description='summarized text form the AI')

class PdfGeneratorTool(BaseTool):
    name: str = ''
    description = ''
    args_schema: Type[BaseModel] = PdfGeneratorInput

    def _run(self, summarize_text: str) -> str:
        pdf = FPDF(orientation='P',
                   unit='mm',
                   format='a4')

        pdf.add_page()
        pdf.set_font('Helvetica')
        pdf.cell(text=f'{summarize_text}')
        pdf.output('test.pdf')

        return ''