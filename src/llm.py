import os

def generate_answer(query, context, sources):
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if api_key:
        try:
            from google import genai
            client = genai.Client(api_key=api_key)
            prompt = f"""You are a Tier-1 customer support AI employee.
Answer ONLY from the supplied knowledge base. If the context does not contain
enough information, say that the request should be escalated.

Knowledge base:
{context}

Customer question:
{query}

Give a concise, professional answer. Do not invent policies, prices, or actions."""
            response = client.models.generate_content(
                model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
                contents=prompt,
            )
            return response.text.strip()
        except Exception as exc:
            return (
                "I could not reach the configured AI provider, so I am escalating "
                "this request for human review.\n\n"
                f"Technical reason: `{type(exc).__name__}`"
            )

    # Deterministic fallback so the application still runs without an API key.
    return (
        "Based on the available support knowledge, here is the relevant guidance:\n\n"
        + context.split("\n\n")[0]
        + "\n\nIf this does not resolve the issue, please contact a human support representative."
    )
