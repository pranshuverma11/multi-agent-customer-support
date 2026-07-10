from groq import Groq


class RouterAgent:

    def __init__(self, client: Groq):
        self.client = client

    def route(self, user_query: str):

        prompt = f"""
You are an intelligent routing agent for a customer support system.

Your job is ONLY to classify the customer's question.

Choose ONLY ONE category from:

FAQ
BILLING
SHIPPING
TECHNICAL

Classification Rules:

FAQ:
- company information
- refund policy
- return policy
- business hours
- contact information
- general questions

BILLING:
- invoices
- payments
- charges
- subscriptions
- pricing
- refunds for completed payments

SHIPPING:
- order tracking
- delivery
- shipment
- package location
- courier
- dispatch

TECHNICAL:
- login problems
- password reset
- bugs
- website issues
- application errors

Reply ONLY with one of these words:
FAQ
BILLING
SHIPPING
TECHNICAL

Customer Question:
{user_query}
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