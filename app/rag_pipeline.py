from groq import Groq

client = Groq()

def ask_llm(context, question):

    prompt = f"""
    Context:
    {context}

    Question:
    {question}

    Answer only from context.
    """

    response = client.chat.completions.create(
        model='llama3-70b-8192',
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content