# Nistula Technical Assessment

AI-powered guest messaging backend built using FastAPI and Anthropic Claude.

---

## Features

- Receives guest messages via webhook
- Normalizes message format into unified schema
- Classifies guest query type
- Sends prompt to Claude API
- Generates drafted reply
- Calculates confidence score
- Determines action:
  - auto_send
  - agent_review
  - escalate

---

## Project Structure

nistula-technical-assessment/
│── app/
│   ├── main.py
│   ├── models.py
│   ├── classifier.py
│   ├── claude_service.py
│   ├── confidence.py
│   ├── prompts.py
│   └── utils.py
│
│── tests/
│   ├── test_webhook.py
│   ├── test_classifier.py
│   └── test_confidence.py
│
│── schema.sql
│── thinking.md
│── requirements.txt
│── .env.example
│── README.md

---

## Setup

### 1. Clone repository

```bash
git clone <repo_url>
cd nistula-technical-assessment

2. Create virtual environment
python -m venv venv

Activate:

Windows:

.\venv\Scripts\activate

Mac/Linux:

source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
4. Configure environment

Create .env:

ANTHROPIC_API_KEY=your_api_key_here
5. Run server
uvicorn app.main:app --reload
API Docs

Open:

http://127.0.0.1:8000/docs

Run Tests
python -m pytest
Confidence Logic
Query Type	Score
pre_sales_availability	0.92
pre_sales_pricing	0.90
post_sales_checkin	0.88
special_request	0.75
general_enquiry	0.72
complaint	0.45
Action Rules
score > 0.85 → auto_send
score 0.60–0.85 → agent_review
score < 0.60 → escalate
complaint always → escalate