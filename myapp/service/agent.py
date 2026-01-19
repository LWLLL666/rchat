from myapp.dao.tcm import *
# 中医药材搜索
def build_prompt(user_question, herbs):
    knowledge = ""
    for h in herbs:
        knowledge += f"""
药材名称：{h['name']}
功效：{h['effect']}
用法：{h['usage']}
禁忌：{h['taboo']}
"""

    prompt = f"""
你是一名中医药知识助手。
请根据以下【知识库内容】回答用户问题。

【知识库内容】
{knowledge}

【用户问题】
{user_question}

请基于知识库回答，不要编造。
"""
    return prompt

import subprocess
import json

def ask_qwen(prompt):
    result = subprocess.run(
        ["ollama", "run", "qwen:7b"],
        input=prompt,
        text=True,
        capture_output=True
    )
    return result.stdout

def chat_with_knowledge(user_question):
    herbs = search_herb(user_question)

    if herbs:
        prompt = build_prompt(user_question, herbs)
    else:
        prompt = user_question

    return ask_qwen(prompt)

