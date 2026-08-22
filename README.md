# 🤖 Customer Support AI Employee

An AI-powered Tier-1 customer support system that uses Retrieval-Augmented Generation (RAG) to provide knowledge-grounded responses and confidence-based human escalation.

## 📌 Problem Statement

Customer support teams receive a large number of repetitive Tier-1 queries related to billing, technical issues, and account access.

The goal of this project is to build an AI support employee that can:

- Understand customer queries
- Identify the relevant support category
- Retrieve information from the support knowledge base
- Generate grounded responses
- Provide source attribution
- Estimate response confidence
- Escalate uncertain queries to human support

---

## 🚀 Features

- AI-powered customer support
- Tier-1 query triage
- RAG-based knowledge retrieval
- Knowledge-grounded responses
- Confidence scoring
- Configurable escalation threshold
- Human escalation for uncertain queries
- Source attribution
- Billing support
- Technical support
- Account access support
- Streamlit web interface

---

## 🏗️ Architecture

```text
                    Customer Query
                          │
                          ▼
                  Query Classification
                          │
                          ▼
                 Knowledge Retrieval
                          │
                          ▼
                     RAG Pipeline
                          │
                          ▼
                  Response Generation
                          │
                          ▼
                 Confidence Evaluation
                     /           \
                    /             \
              High Confidence    Low Confidence
                   │                   │
                   ▼                   ▼
            Grounded Answer      Human Escalation
                   │
                   ▼
              Source Citation
