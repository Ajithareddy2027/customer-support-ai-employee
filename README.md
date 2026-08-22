# Supervity — Customer Support AI Employee

A lightweight Tier-1 customer-support AI employee built for the Supervity FDE technical screening assessment.

## Features

- Classifies requests into Billing, Technical, Account Access, or Out of Scope.
- Retrieves relevant content from a small local knowledge base.
- Generates grounded answers with Gemini when `GEMINI_API_KEY` is configured.
- Works without an API key using a deterministic fallback, so the demo can still run.
- Uses an explicit confidence threshold for human escalation.
- Shows the escalation rationale and retrieved source files.
- Streamlit chat UI.

## Architecture

User → Streamlit UI → Intent Classifier → Knowledge Retrieval → Confidence Gate → Gemini / Fallback → Grounded Response

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add GEMINI_API_KEY to .env if desired
streamlit run app.py
```

## Deployment

Recommended: Streamlit Community Cloud.

1. Push this repository to GitHub.
2. Create a new Streamlit app from the repository.
3. Main file: `app.py`.
4. Add `GEMINI_API_KEY` as a secret if using Gemini.
5. Deploy.

## Demo scenarios

1. Billing: "I was charged twice for my subscription."
2. Technical: "My dashboard is not loading."
3. Account Access: "I forgot my password and cannot login."
4. Escalation: "Can you book me a flight to Delhi?"

## Assumptions

- The SaaS product and knowledge base are fictional/synthetic.
- The knowledge base is the source of truth for supported FAQs.
- Confidence below the configured threshold triggers human escalation.
- The prototype does not modify customer accounts or issue refunds.
- No real customer data is used.

## Assessment alignment

The solution demonstrates ticket classification, retrieval over a knowledge base, visible low-confidence/out-of-scope escalation, and a simple end-to-end chat UI.
