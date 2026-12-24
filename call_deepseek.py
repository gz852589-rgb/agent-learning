import os
from openai import OpenAI

# 三样东西决定调哪里、用什么钥匙、找哪个模型
API_KEY = os.environ.get("DEEPSEEK_API_KEY")
BASE_URL = "https://api.deepseek.com/v1"
MODEL = "deepseek-chat"

if not API_KEY:
    raise SystemExit("没读到 DEEPSEEK_API_KEY，先设环境变量并重开 VS Code")

print("密钥长度：", len(API_KEY))

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

resp = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "你是资深工程助手，用词专业，回答不超过三句话。"},
        {"role": "user", "content": "用一句话说明什么是混凝土坍落度。"},
    ],
    temperature=0.3,
)

print("回答：", resp.choices[0].message.content)
print("结束原因：", resp.choices[0].finish_reason)
print("用量：", resp.usage)
