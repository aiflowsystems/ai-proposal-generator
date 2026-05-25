from openai import OpenAI
from datetime import datetime

client = OpenAI(
    api_key="YOUR_API_KEY"
)

current_date = datetime.now().strftime("%Y-%m-%d")
output_filename = f"proposal_{current_date}.txt"

with open("job_post.txt", "r", encoding="utf-8") as file:
    job_post = file.read()

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "user",
            "content": f"""
Write a short, professional freelance proposal for this job post.

Rules:
- Keep it concise
- Sound human and confident
- Mention relevant experience with Python, AI tools, APIs, and automation
- Do not sound generic
- Do not overpromise

Job Post:
{job_post}
"""
        }
    ]
)

proposal = response.choices[0].message.content

with open(output_filename, "w", encoding="utf-8") as file:
    file.write(proposal)

print(f"Proposal saved to {output_filename}")