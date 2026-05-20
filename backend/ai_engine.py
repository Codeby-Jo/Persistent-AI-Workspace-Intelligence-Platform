from openai import OpenAI

from dotenv import load_dotenv

import os

from company_memory import get_full_context

load_dotenv()


client = OpenAI(

    api_key=os.getenv("OPENROUTER_API_KEY"),

    base_url="https://openrouter.ai/api/v1"
)


def ask_ai(question):

    context = get_full_context()

    prompt = f"""

    You are an AI Workspace Intelligence Assistant.

    Workspace Context:
    {context}

    User Question:
    {question}

    Give concise operational intelligence answers.

    """

    completion = client.chat.completions.create(

        model="openai/gpt-3.5-turbo",

        messages=[

            {
                "role": "system",
                "content": "You are a Company Brain AI."
            },

            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return completion.choices[0].message.content