from crewai import Agent
from crewai_tools import Tool
from tools import FinancialDocumentTool

# This wrapper is necessary for CrewAI to understand how to use your function
pdf_extraction_tool = Tool(
    name="ReadFinancialPDF",
    func=FinancialDocumentTool.read_data_tool,
    description="Extracts all text content from a provided PDF file path."
)

verifier_agent = Agent(
    role='Data Verification Specialist',
    goal='Ensure the provided PDF is the correct Tesla Q2 2025 report.',
    backstory='You check document headers and dates to ensure data accuracy.',
    verbose=True,
    allow_delegation=False,
    tools=[pdf_extraction_tool]
)

analyst_agent = Agent(
    role='Financial Analyst',
    goal='Extract key financial metrics including Revenue, Net Income, and Cash Flow.',
    backstory='You specialize in identifying core performance indicators from financial text.',
    verbose=True,
    allow_delegation=False,
    max_iter=10 
)