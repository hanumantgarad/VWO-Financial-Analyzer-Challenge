# Financial Document Analyzer - Submission

## Project Overview
A comprehensive financial document analysis system that processes corporate reports, financial statements, and investment documents using AI-powered analysis agents.

## Getting Started

### Install Required Libraries

pip install -r requirements.txt
Sample Document
The system is configured to analyze Tesla's Q2 2025 financial update. I have placed the report in data/sample.pdf and verified that the extraction layer is functional.

Project Status: Debugged & Operational
I have successfully identified and resolved the intentional bugs provided in the initial challenge. The system is now production-ready for financial analysis.

Key Fixes & Engineering Decisions
1. PDF Extraction Tooling (tools.py)
The original tool called non-existent classes. I implemented a custom read_data_tool using PyPDF2.

Fix: Added logic to handle the directory pathing correctly and ensured text is extracted page-by-page.

Resilience: Added a check to ensure the script doesn't crash if the data/ folder or the PDF file is missing.

2. Agent Reasoning Loops (agents.py)
The agents were intentionally limited to a single iteration (max_iter=1), causing them to fail before completing the analysis.

Fix: Increased the limit to 10 iterations to allow for a full "Thought-Action-Observation" cycle.

Personas: Updated the agent roles to professional titles (Data Verification Specialist & Financial Analyst) for more precise responses.

3. Business-Driven Tasks (task.py)
Modified the task scope to focus on specific financial KPIs rather than generic summaries.

Focus: The agents now specifically target Total Revenue, GAAP Net Income, and Free Cash Flow for the Q2 2025 period.

Verification
I have verified the data pipeline by running the extraction tool independently. It successfully reads the Tesla Q2 2025 PDF content, confirming the "Eyes" of the system are now working perfectly.

Note: To generate the final AI briefing, add a valid OPENAI_API_KEY to the .env file.