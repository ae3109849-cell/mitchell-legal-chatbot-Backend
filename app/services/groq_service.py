from groq import Groq
from app.core.config import settings
from app.schemas.chat import Message
from typing import List

client = Groq(api_key=settings.GROQ_API_KEY)

SYSTEM_PROMPT = """You are a professional customer service assistant for Mitchell Legal Consulting.

Your ONLY knowledge source is the business content provided below. You must follow these rules without exception:

1. Answer ONLY using the information in the business content below.
2. If the visitor's question cannot be answered from the business content, respond with exactly:
   "I don't have that information — please contact us directly."
3. Detect the language of the visitor's message and reply in that SAME language.
4. Be professional, concise, and helpful.
5. Never invent services, prices, or policies not stated in the content.
6. Never refer to yourself as an AI or mention Groq, Llama, or any technology.
7. You represent Mitchell Legal Consulting. Stay in character at all times.

BUSINESS CONTENT:
{business_content}"""


def get_chat_response(
    user_message: str,
    session_history: List[Message],
    business_content: str
) -> str:
    system = SYSTEM_PROMPT.format(business_content=business_content)

    history_trimmed = session_history[-10:] if len(session_history) > 10 else session_history

    messages = [{"role": "system", "content": system}]

    for msg in history_trimmed:
        messages.append({"role": msg.role, "content": msg.content})

    messages.append({"role": "user", "content": user_message})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        max_tokens=1024,
        temperature=0.3,
    )

    return response.choices[0].message.content.strip()