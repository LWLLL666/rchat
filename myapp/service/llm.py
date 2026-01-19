# services/llm_service.py
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama import ChatOllama
from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.runnables import RunnableWithMessageHistory

from myapp.service.model import get_session_model
from myapp.service.prompt import get_key_prompt
from myapp.service.chat import *
from myapp.service.knowledge import build_tcm_knowledge_context

def build_dynamic_prompt(session_id, question):
    model_cfg = get_session_model(session_id)
    prompt_cfg = get_key_prompt(model_cfg["prompt_template_key"])

    system_prompt = prompt_cfg["system_prompt"]
    user_prompt = prompt_cfg["user_prompt"] or "{question}"

    # ⭐ 知识库拼接
    if model_cfg["use_knowledge"] == 1:
        knowledge = build_tcm_knowledge_context(question)
        if knowledge:
            system_prompt += "\n\n" + knowledge

    messages = [
        ("system", system_prompt),
    ]

    if prompt_cfg["use_history"] == 1:
        messages.append(MessagesPlaceholder("chat_history"))

    messages.append(("human", user_prompt))

    return ChatPromptTemplate.from_messages(messages)


def build_prompt_from_db(prompt_cfg):
    """
    prompt_cfg 来自数据库
    """
    messages = []

    # 1. system prompt
    if prompt_cfg.get("system_prompt"):
        messages.append(("system", prompt_cfg["system_prompt"]))

    # 2. 是否使用历史
    if prompt_cfg.get("use_history"):
        messages.append(MessagesPlaceholder("chat_history"))

    # 3. user prompt（必须）
    user_prompt = prompt_cfg.get("user_prompt") or "{question}"
    messages.append(("human", user_prompt))

    return ChatPromptTemplate.from_messages(messages)


# 会话历史缓存（内存）
_session_history = {}


def get_history(session_id):
    if session_id not in _session_history:
        _session_history[session_id] = ChatMessageHistory()
    return _session_history[session_id]


def build_llm(model_key, temperature):
    return ChatOllama(
        model=model_key,
        temperature=temperature,
        top_p=0.9,
        num_predict=2048
    )


# v1 版本数据库模板
# def build_chain(session_id):
#     model_cfg = get_session_model(session_id)

#     # 从数据库读取 Prompt
#     prompt_cfg = get_key_prompt(model_cfg["prompt_template_key"])
#     if not prompt_cfg:
#         raise ValueError("Prompt template not found")

#     llm = build_llm(
#         model_cfg["model_key"],
#         model_cfg["temperature"]
#     )

#     prompt = build_prompt_from_db(prompt_cfg)

#     return RunnableWithMessageHistory(
#         prompt | llm,
#         get_session_history=get_history,
#         input_messages_key="question",
#         history_messages_key="chat_history"
#     )

# v2 优化版本（动态构建 Prompt）
def build_chain(session_id, question):
    model_cfg = get_session_model(session_id)

    llm = build_llm(
        model_cfg["model_key"],
        model_cfg["temperature"]
    )

    prompt = build_dynamic_prompt(session_id, question)

    return RunnableWithMessageHistory(
        prompt | llm,
        get_session_history=get_history,
        input_messages_key="question",
        history_messages_key="chat_history"
    )


def chat_stream_service(session_id, question):
    # 1. 保存用户消息
    save_message(session_id, "user", question)

    chain = build_chain(session_id, question)

    full_answer = ""

    for chunk in chain.stream(
        {"question": question},
        config={"configurable": {"session_id": session_id}}
    ):
        if chunk.content:
            full_answer += chunk.content
            yield f"data:{chunk.content}\n\n"

    # 2. 保存 AI 消息
    save_message(session_id, "ai", full_answer)