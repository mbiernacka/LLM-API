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
@app.get("/")
def read_root():
    return {"message": "Welcome to the LLM Text Analyzer API. Use the /analyze endpoint to analyze text."}

# Define a POST endpoint for text analysis
@app.post("/analyze", response_model=AnalysisResponse)
def analyze_endpoint(request: TextRequest):
    # 1. Edge Case: Input Validation (Before doing any expensive AI calls)
    # Check if the text is empty or contains only spaces
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Input text cannot be empty.")
    
    # Check if the text exceeds a certain length (e.g., 1000 characters)
    if len(request.text) > 1000:
        raise HTTPException(status_code=4000, detail="Input text exceeds the maximum allowed length of 1000 characters.")
    
    # 2. Safe execution of the LLM service call with error handling
    try:
        # Call the LLM service to analyze the text
        result = analyze_text_with_llm(request.text)
        # Return the analysis result as a response
        return AnalysisResponse(**result)
    
    except Exception as e:
        # Log the actual technical error to the terminal for the backend engineers
        print(f"Internal System Error: {e}")
        
        # Return a safe, generic error to the end user
        # 503 means "Service Unavailable"
        raise HTTPException(
            status_code=503, 
            detail="The AI analysis service is temporarily unavailable. Please try again later."
        )