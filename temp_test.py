import os
from openai import OpenAI

API_KEY = os.environ.get("DEEPSEEK_API_KEY")
BASE_URL = "https://api.deepseek.com/v1"
MODEL = "deepseek-chat"

if not API_KEY:
    raise SystemExit("没读到 DEEPSEEK_API_KEY，先设环境变量并重开 VS Code")

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

question = "给我 5 条工地安全宣传标语，每条不超过 12 个字。"

for t in [0, 0.5, 1.0]:
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": question}],
        temperature=t,
    )
    print("=" * 40)
    print("温度：", t)
    print(resp.choices[0].message.content)
