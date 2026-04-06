import os
import json
from dotenv import load_dotenv
import google.generativeai as genai
from schemas import AIAnalysisOutput

load_dotenv()

# Initialize API Key
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

def analyze_ticket(title: str, description: str) -> dict:
    if not api_key:
        print("WARNING: GEMINI_API_KEY is not set. Using mock AI response.")
        return get_mock_ai_response(title, description)

    prompt = f"""
You are an intelligent IT support ticket analyzer. 
Please analyze the following ticket and provide a structured JSON response.

Ticket Title: {title}
Ticket Description: {description}

Rules:
1. categorize into: Billing, Bug, Access, HR, Server, DB, Feature, Other
2. severity: Critical, High, Medium, Low. (DB/Server down=Critical, Access/Legal=High)
3. recommended_resolution_path: "Auto-resolve" or "Assign to department". If it's a simple FAQ, password reset, or basic policy question, choose "Auto-resolve".
4. sentiment: Frustrated, Neutral, Polite.
5. If Auto-resolve, provide auto_response_text that actually answers their question professionally.

Return valid JSON exactly matching the requested schema.
"""
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json",
                response_schema={
                    "type": "object",
                    "properties": {
                        "ticket_category": {"type": "string"},
                        "ai_summary": {"type": "string"},
                        "severity": {"type": "string"},
                        "recommended_resolution_path": {"type": "string"},
                        "sentiment": {"type": "string"},
                        "suggested_department": {"type": "string"},
                        "confidence_score": {"type": "number"},
                        "estimated_resolution_time": {"type": "string"},
                        "auto_response_text": {"type": "string"}
                    },
                    "required": ["ticket_category", "ai_summary", "severity", "recommended_resolution_path", "sentiment", "confidence_score", "estimated_resolution_time"]
                }
            )
        )
        data = json.loads(response.text)
        return data
    except Exception as e:
        print(f"Error during AI analysis: {e}")
        return get_mock_ai_response(title, description)

def get_mock_ai_response(title: str, description: str) -> dict:
    text_lower = (title + description).lower()
    auto_resolve = "password" in text_lower or "leave" in text_lower
    
    return {
        "ticket_category": "Access" if "password" in text_lower else ("HR" if "leave" in text_lower else "Bug"),
        "ai_summary": f"User is requesting help with: {title}",
        "severity": "Medium",
        "recommended_resolution_path": "Auto-resolve" if auto_resolve else "Assign to department",
        "sentiment": "Neutral",
        "suggested_department": "IT" if auto_resolve else "Engineering",
        "confidence_score": 85.0,
        "estimated_resolution_time": "1 hour",
        "auto_response_text": "Here are the HR policies/password instructions you requested..." if auto_resolve else None
    }
