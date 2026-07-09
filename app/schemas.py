from pydantic import BaseModel
from typing import List

# What is expected from the user
class TextRequest(BaseModel):
    text: str
    
# What is expected from the model
class AnalysisResponse(BaseModel):
    sentiment: str
    keywords: List[str]
    suggested_reply: str

