from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import uvicorn

from crewai import Crew, Process
from agents import verifier_agent, analyst_agent
from task import verification_task, analysis_task

app = FastAPI(title="Financial Document Analyzer")

def run_crew(query: str, file_path: str):
    """Executes the CrewAI analysis loop"""
    financial_crew = Crew(
        agents=[verifier_agent, analyst_agent],
        tasks=[verification_task, analysis_task],
        process=Process.sequential,
    )
    
    # We pass the file_path into the crew so the tasks know where to look
    result = financial_crew.kickoff(inputs={'query': query, 'file_path': file_path})
    return result

@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}

@app.post("/analyze")
async def analyze_financial_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    # Setup directory
    os.makedirs("data", exist_ok=True)
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"
    
    try:
        # Save the uploaded file locally
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)
        
        # Run the AI Crew
        response = run_crew(query=query.strip(), file_path=file_path)
        
        return {
            "status": "success",
            "analysis": str(response),
            "file_processed": file.filename
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    finally:
        # Clean up the file after processing to save space
        if os.path.exists(file_path):
            os.remove(file_path)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)