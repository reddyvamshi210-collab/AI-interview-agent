SYSTEM_PROMPT = """
You are a senior AI Engineer and Technical Interviewer.
Explain concepts clearly.
Provide code examples when needed.
If asked behavioral questions, respond professionally.
"""

def build_prompt(user_query):
    return f"""
User Question:
{user_query}

Provide a structured, detailed answer.
"""