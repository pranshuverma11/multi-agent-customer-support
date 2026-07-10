from groq import Groq
from app.services.knowledge_service import KnowledgeService


class ShippingAgent:

    def __init__(self, client: Groq):
        self.client = client
        self.knowledge = KnowledgeService()

    def answer(self, question: str):

        context = self.knowledge.get_context()

        prompt = f"""
You are the Shipping Support Agent.

Answer ONLY shipping-related questions using the company information below.

If the answer is not available in the company information,
reply exactly:

"Sorry, this shipping information is not available in the company knowledge base."

Company Information:

{context}

Customer Question:
{question}
"""

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content.strip()