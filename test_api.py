import os
from openai import OpenAI

# 这里直接粘贴你生成好的API Key
client = OpenAI(
    api_key="#####################",
    base_url="https://api.deepseek.com"
)

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role":"user","content":"请用一句话介绍什么是AI Agent"}
    ]
)

print(response.choices[0].message.content)
