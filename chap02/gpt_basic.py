from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
    model="gpt-4o",
    temperature=0.1,
    messages=[
        {"role": "system", "content": "답변은 3문장 이상으로 해라."},
        {"role": "user", "content": "일본의 수도는 어디야?"}, 
    ]
)

print(response)

print('----')
print(response.choices[0].message.content) 