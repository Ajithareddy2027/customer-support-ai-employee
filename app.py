import os
import streamlit as st
from dotenv import load_dotenv
from src.classifier import classify_message
from src.rag import retrieve_context
from src.llm import generate_answer
from src.escalation import escalation_decision

load_dotenv()

st.set_page_config(page_title="Customer Support AI Employee", page_icon="🤖", layout="wide")

st.title("🤖 Customer Support AI Employee")
st.caption("Tier-1 triage • RAG-grounded answers • Explainable human escalation")

with st.sidebar:
    st.header("System Controls")
    threshold = st.slider("Escalation confidence threshold", 0.50, 0.95, 0.75, 0.05)
    st.info("Queries below the threshold or without relevant knowledge are escalated.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

query = st.chat_input("Ask a customer-support question...")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    category, confidence = classify_message(query)
    context, sources = retrieve_context(query)
    should_escalate, reason = escalation_decision(confidence, context, threshold)

    with st.chat_message("assistant"):
        st.markdown(f"**Category:** {category}  \n**Confidence:** {confidence:.0%}")

        if should_escalate:
            response = (
                "### ⚠️ Human escalation required\n\n"
                f"**Reason:** {reason}\n\n"
                "A human support representative should review this request."
            )
        else:
            response = generate_answer(query, context, sources)
            if sources:
                response += "\n\n**Sources**\n" + "\n".join(f"- `{s}`" for s in sources)

        st.markdown(response)
        if not should_escalate and sources:
            with st.expander("Retrieved knowledge"):
                st.text(context)

    st.session_state.messages.append({"role": "assistant", "content": response})
