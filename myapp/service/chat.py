# myapp/service/chat_service.py
from myapp.dao.chat import *
from ollama_qwen.ollama_qwen import my_chat


def new_chat(user_id):
    return create_session(user_id)


def list_chats(user_id):
    return get_sessions(user_id)


def load_history(session_id):
    return get_history(session_id)


def delete_chat(session_id):
    delete_session(session_id)


def rename_chat(session_id, title):
    rename_session(session_id, title)


def chat_stream(question, session_id):
    # 1. 保存用户消息
    save_message(session_id, "user", question)

    # 2. LLM 流式输出
    full_answer = ""
    for chunk in my_chat(question, session_id):
        full_answer += chunk
        yield f"data:{chunk}\n\n"

    # 3. 保存 AI 消息
    save_message(session_id, "ai", full_answer)

