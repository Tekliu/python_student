import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")

def get_response(system_prompt,prompt_list):
    response = client.chat.completions.create(
    model="deepseek-v4-pro",
    messages=[
        {"role": "system", "content": system_prompt},
        *prompt_list
    ],
    stream=True,

    extra_body={"thinking": {"type": "disabled"}}
)
    # return response.choices[0].message.content   针对非流式输出
    for chunk in response:
        if chunk.choices[0].delta.content: 
            content=chunk.choices[0].delta.content
  
