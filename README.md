# Advanced AI Ticketing System

## 🚀 Project Overview
A smart internal ticketing platform designed to leverage AI for automated triage, intelligent assignment, and real-time auto-resolution of employee support queries. By integrating Generative AI (Gemini 1.5), the system automatically processes incoming tickets, reading free-text input to structure a JSON payload determining the exact category, severity, sentiment, confidence score, and routing paths. 

If a ticket matches the criteria for a simple fix (e.g. password resets, leave policies), the AI generates an "auto-response" immediately resolving the ticket. Otherwise, it uses load-aware matching to assign the ticket to the most relevant available employee.

## 🏗 Architecture Flow
1. **User submits ticket** via the frontend interface.
2. **AI analyzes ticket** (using Gemini LLM).
3. **Structured JSON is generated** capturing urgency, sentiment, and category.
4. **If auto-resolvable** → A helpful response is instantly generated and returned.
5. **Else** → The ticket is smartly routed to the correct department + matched with the most available employee based on their current workload footprint.
6. **Ticket lifecycle is tracked** with a rigorous history audit trail.
7. **Analytics dashboard updates** in real-time mapping KPIs.

## 🧠 Prompt Engineering
To ensure consistent and structured AI output, we designed a prompt that forces the LLM to return a strict JSON format.

**Key Design Decisions:**
* The AI is instructed to always return structured JSON instead of free text.
* This ensures routing logic depends only on AI output (as required in assignment).
* Categories, severity, and sentiment are restricted to predefined values to avoid randomness.
* A confidence score is included to evaluate AI reliability.

**Example Prompt:**
```text
You are an AI ticket classifier. Analyze the given ticket and return a JSON with:

category (Billing, Bug, Access, HR, Server, DB, Feature, Other)
summary (2-3 sentences)
severity (Critical, High, Medium, Low)
resolution_path (Auto-resolve or Assign)
sentiment (Frustrated, Neutral, Polite)
suggested_department
suggested_employee
confidence_score (0-100)
estimated_resolution_time

Only return valid JSON. Do not include any extra text.
```
**Why this works:**
* Eliminates ambiguity in routing logic
* Makes backend deterministic
* Improves reliability of AI decisions

## 🤖 AI in Action (Examples)

**Example 1: Auto-resolution**
* **Input:** "I forgot my password and can't login"
* **Output:**
  * Category: Access
  * Severity: Low
  * Resolution: Auto-resolve
  * Response: Password reset instructions

**Example 2: Routing to HR**
* **Input:** "How do I apply for leave?"
* **Output:**
  * Category: HR
  * Severity: Low
  * Resolution: Auto-resolve

**Example 3: Critical Issue**
* **Input:** "Our production server is down"
* **Output:**
  * Category: Server
  * Severity: Critical
  * Resolution: Assign
  * Department: Engineering / DevOps

## ⏰ Escalation Logic
High and Critical tickets are automatically reassigned and escalated if they are not picked up within 2 hours to ensure faster resolution.
```python
if ticket.severity in ["High", "Critical"] and not assigned_within_2_hours:
    reassign_ticket()
```

## 🔁 Feedback Loop
Users can mark auto-resolved tickets as Helpful or Not Helpful via a direct UI interaction. This loop helps track AI performance securely in the database and computes the overall auto-resolution success rate.

## 💻 Tech Stack
* **Backend:** Python, FastAPI, SQLite, SQLAlchemy, Pydantic, Google Generative AI (Gemini)
* **Frontend:** React (Vite setup), TypeScript, TailwindCSS (with custom Glassmorphism UI), Recharts, Lucide Icons

## 🛠 Setup Instructions

### Pre-requisites
- Python 3.10+
- Node.js 18+ (for running the React Server)

### Backend Setup
1. Open a terminal and navigate to the `backend/` directory.
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file in the `backend/` directory and add your API key:
   ```env
   GEMINI_API_KEY=your_google_gemini_key_here
   ```
4. Run the server: `uvicorn main:app --reload`
   The backend will be available at `http://127.0.0.1:8000`. API Docs are at `http://127.0.0.1:8000/docs`.

### Frontend Setup
1. Open a new terminal and navigate to the `frontend/` directory.
2. Install npm dependencies: `npm install`
3. Run the development server: `npm run dev`
4. Open the displayed localhost URL in your browser.

## 📸 Screenshots
*(To be added by user after demonstration)*

- Dashboard View
- Ticket Creation Page
- AI Analysis Output
- Employee Assignment View
- Analytics Dashboard
