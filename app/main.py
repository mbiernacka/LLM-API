from fastapi import FastAPI, HTTPException
from app.schemas import TextRequest, AnalysisResponse
from app.llm_service import analyze_text_with_llm

# Create a FastAPI instance with metadata
app = FastAPI(
    title="LLM Text Analyzer API",
    description="An API that analyzes text using OpenAI's LLM and returns sentiment, keywords, and a suggested reply.",
    version="1.0.0"
)

# Define a GET endpoint for the root path
@ app.get("/")
def read_root():
    return {"message": "Welcome to the LLM Text Analyzer API. Use the /analyze endpoint to analyze text."}

# Define a POST endpoint for text analysis
@app.post("/analyze", response_model=AnalysisResponse)
def analyze_endpoint(request: TextRequest):
    try:
        # Call the LLM service to analyze the text
        result = analyze_text_with_llm(request.text)
        # Return the analysis result as a response
        return AnalysisResponse(**result)
    except Exception as e:
        # Raise an HTTP exception if an error occurs during analysis
        raise HTTPException(status_code=500, detail=str(e))