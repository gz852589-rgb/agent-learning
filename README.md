# agent-learning

零基础转行 AI Agent 的学习仓库。第 1 周内容：环境搭建、第一次模型调用、Git 基础。

## 环境

- Python 3.12
- openai SDK
- DeepSeek API（deepseek-chat）

## 文件说明

- `call_deepseek.py`：最小单次调用示例
- `ask.py`：可交互、可传参的问答小工具
- `temp_test.py`：同一问题的温度对照实验
- `day6-温度对照.md`：实验记录

## 运行方式

1. 设置环境变量 `DEEPSEEK_API_KEY`
2. 交互问答：`python ask.py`
3. 直接提问：`python ask.py 什么是混凝土坍落度`
