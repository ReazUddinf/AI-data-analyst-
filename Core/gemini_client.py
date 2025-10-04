import os, json
import pandas as pd
from google import genai

def init_gemini_client():
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        return None
    return genai.Client(api_key=api_key)

def build_prompt(profile: dict, df: pd.DataFrame, question: str):
    profile_text = json.dumps(profile, indent=2)
    sample_csv = df.head(10).to_csv(index=False)
    if len(sample_csv) > 4000:
        sample_csv = sample_csv[:4000] + "\n...truncated..."
    return f"""
You are a data analyst assistant.
Dataset profile:
{profile_text}

Sample rows:
{sample_csv}

User question: {question}
"""

def ask_gemini(client, prompt, model="gemini-2.0-flash-001"):
    if client is None:
        return "No Gemini client (API key missing)."
    resp = client.models.generate_content(model=model, contents=prompt)
    return getattr(resp, "text", str(resp))
