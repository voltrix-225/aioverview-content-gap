import json
from huggingface_hub import InferenceClient
from config import HF_TOKEN, MODEL_NAME

client = InferenceClient(
    model=MODEL_NAME,
    token=HF_TOKEN
)


def run_gap_analysis(competitors, client_data):

    prompt = f"""
You are an SEO expert.

Compare competitor articles and the client article.

Competitors:
{json.dumps(competitors, indent=2)}

Client:
{json.dumps(client_data, indent=2)}

Identify:
1) Content gaps
2) Missing sections
3) Structural weaknesses
4) 3-5 actionable recommendations
"""

    response = client.chat.completions.create(
        messages=[
        {"role": "user", "content": prompt}
    ],
    max_tokens=600
)

    return response.choices[0].message.content