from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def summarize_chunk(chunk: str):
    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=f"""
You are a senior product manager.

Summarize this meeting section focusing on:
- Key discussions
- Decisions
- Action items

Text:
{chunk}
"""
    )
    return response.text


def summarize_meeting(transcript: str):
    chunks = [transcript[i:i+4000] for i in range(0, len(transcript), 4000)]
    partials = [summarize_chunk(c) for c in chunks]

    final_response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=f"""
Create final structured meeting notes.

Format strictly as:

### Key Discussion Points
### Decisions Made
### Action Items

Partial summaries:
{partials}
"""
    )

    return final_response.text
