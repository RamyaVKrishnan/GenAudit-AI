import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_audit_document(document_text):
    # Using the latest model
    model = genai.GenerativeModel("gemini-2.0-flash")
    
    prompt = f"Analyze this text for ISO 27001 compliance. Return ONLY a valid JSON object. Text: {document_text[:2000]}"
    
    try:
        response = model.generate_content(prompt)
        # Get raw response
        text = response.text.strip()
        
        # Strip markdown wrapper if present using simple string slicing
        if text.startswith('```'):
            text = text.split('\n', 1)[1]
            if text.endswith('```'):
                text = text[:-3]
        
        return json.loads(text.strip())
    except Exception as e:
        return {
            "risk_score": 0,
            "findings": [{"issue": "Error", "severity": "High", "iso_control": "N/A", "recommendation": str(e)}],
            "summary": "AI could not be parsed."
        }