import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# DeepSeek 兼容 OpenAI 接口，需要指定 base_url
client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
)

response = client.chat.completions.create(
    model="deepseek-chat",
    max_tokens=100,
    messages=[{"role": "user", "content": "Hello who are you?"}],
)

print(response.choices[0].message.content)
print(f"\n--- Tokens: input={response.usage.prompt_tokens}, "
      f"output={response.usage.completion_tokens} ---")

