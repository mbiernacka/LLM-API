import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_text_with_llm(text: str) -> dict:
    """
    Analyze the given text using OpenAI's LLM and return the analysis results.
    
    Args:
        text (str): The input text to analyze.
    
    Returns:
        dict: The analysis results from the LLM.
    """

    # Define instructions for the LLM
    prompt = f""" Analyze the text below. Return the result EXCLUSIVELY in JSON format with three keys:
    - "sentiment" (positive, negative, or neutral)
    - "keywords" (a list of the 3 most important keywords)
    - "suggested_reply" (a brief, professional response)
    
    Text to analyze: {text} """
    
    # Call the OpenAI API to get the analysis
    response = client.chat.completions.create(
        model="gpt-4o-mini", # Use the GPT-4o-mini model for analysis
        response_format={"type": "json_object"}, # Request the response in JSON format
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ], # Provide the system and user messages for context
        temperature=0.1 # Low temperature for more deterministic output
    )
    
    # Extract the content from the response
    return json.loads(response.choices[0].message.content)