import os
import sys
from openai import OpenAI

API_KEY = os.environ.get("DEEPSEEK_API_KEY")
BASE_URL = "https://api.deepseek.com/v1"
MODEL = "deepseek-chat"

if not API_KEY:
    raise SystemExit("没读到 DEEPSEEK_API_KEY，先设环境变量并重开 VS Code")

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

def ask(question, temperature=0.3):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "你是工程助手，回答不超过三句话。"},
            {"role": "user", "content": question},
        ],
        temperature=temperature,
    )
    answer = resp.choices[0].message.content
    used = resp.usage.total_tokens
    return answer, used
if len(sys.argv) > 1:
    question = " ".join(sys.argv[1:])
    answer, used = ask(question)
    print(answer)
    print(f"（本次用到 {used} 个 token）")
else:
    print("输入问题后回车提问，输入 quit 退出。")
    while True:
        question = input("你问：")
        if question.strip() == "quit":
            break
        if question.strip() == "":
            continue
        answer, used = ask(question)
        print("答：", answer)
        print(f"（本次用到 {used} 个 token）")
        print()