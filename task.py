from crewai import Task
from agents import verifier_agent, analyst_agent

# Task 1: Verify the document
verification_task = Task(
    description="Read the PDF file located at {file_path}. Verify if it is the Tesla Q2 2025 financial report.",
    expected_output="A confirmation that the document is correct and covers the Q2 2025 period.",
    agent=verifier_agent
)

# Task 2: Analyze the KPIs
analysis_task = Task(
    description="Using the text from {file_path}, extract: Total Revenue, GAAP Net Income, and Free Cash Flow.",
    expected_output="A clean summary of the three requested financial metrics.",
    agent=analyst_agent,
    context=[verification_task]
)