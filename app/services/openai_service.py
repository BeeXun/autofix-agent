import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def analyze_issue(title: str, body: str):
    prompt = f"""
You are a senior software engineer.

Analyze the following GitHub issue and provide:
1. Possible root cause
2. Suggested fix
3. Example code patch

Issue Title:
{title}

Issue Description:
{body}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content