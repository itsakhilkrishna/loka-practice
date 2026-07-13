from openai import OpenAI
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)


def grade_job(job_description):

    response = client.chat.completions.create(

        model="openai/gpt-4.1-mini",

        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": job_description
            }
        ]

    )

    return response.choices[0].message.content