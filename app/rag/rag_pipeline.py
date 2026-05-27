import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def ask_llm(context, question):

    prompt = f"""
    You are a placement assistant.

    Answer ONLY from the provided context.

    If answer is unavailable,
    say:
    'I don't have enough information.'

    Context:
    {context}

    Question:
    {question}
    """

    response = client.chat.completions.create(
        model='llama3-70b-8192',
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content