from fastapi import FastAPI, Form, HTTPException
import os

from crewai import Crew
from agents import financial_analyst, verifier, risk_assessor, investment_advisor   
from tasks import analyze_financial_document, verification_task, risk_assessment, investment_analysis

app = FastAPI(title="Financial Document Analyzer")


def run_crew(query: str, file_path: str):
    """
    Runs the CrewAI workflow with the uploaded financial document.
    """

    financial_crew = Crew(
    agents=[
        verifier,
        financial_analyst,
        risk_assessor,
        investment_advisor
    ],
    tasks=[
         verification_task,
        analyze_financial_document,
        risk_assessment,
        investment_analysis,
    ],
    verbose=True
    )
    result = financial_crew.kickoff(
        {
            "query": query,
            "path": file_path  
        }
    )

    return result


@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}


@app.get("/analyze")
async def analyze_document(
    query: str = Form(default="Analyze this financial document for investment insights"),
):
    """
    Analyze a financial document using CrewAI.
    """

    file_path = f"data/sample.pdf"
    try:
        # Ensure document exists
        if not os.path.exists(file_path):         
            raise HTTPException(
                status_code=400,
                detail="Financial document not found."
            )

        # Validate query
        if not query or query.strip() == "":
            query = "Analyze this financial document for investment insights"

        # Run Crew
        response = run_crew(
            query=query.strip(),
            file_path=file_path
        )
        markdown_content = f"""# Financial Document Analysis

        ## Query
        {query}

        ## Analysis Result
        {response}
        """
        output_file = f"outputs/output.md"

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(markdown_content)

        # SUCCESS RESPONSE
        return {
            "status": "success",
            "query": query,
            "analysis": str(response), 
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing financial document: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True
    )

