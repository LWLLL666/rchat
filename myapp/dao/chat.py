# myapp/dao/chat.py
from myapp.db import execute, fetchall, fetchone
import uuid
from datetime import datetime

# 保存提示词配置
def update_prompt_config(session_id, template_key, template_name,system_prompt,user_prompt,use_history,description):
    sql = """
    UPDATE prompt_template
    SET template_key=%s,
        template_name=%s,
        system_prompt=%s,
        user_prompt=%s, 
        use_history=%s,
        description=%s,
        create_time=%s
    WHERE id=%s
    """
    execute(sql, (template_key, template_name, system_prompt, user_prompt, use_history, description, datetime.now(), session_id))

def get_prompt_template_by_key(template_key):
    sql = """
    SELECT template_key, template_name, system_prompt, user_prompt, use_history, description
    FROM prompt_template
    WHERE template_key=%s
    """
    row = fetchone(sql, (template_key,))
    if not row:
        return None
    return {
        "template_key": row[0],
        "template_name": row[1],
        "system_prompt": row[2],
        "user_prompt": row[3],
        "use_history": row[4],
        "description": row[5]
    }



# 保存模型配置
def update_model_config(session_id, model_key, temperature,use_knowledge,prompt_template_key):
    sql = """
    UPDATE chat_session
    SET model_key=%s,
        temperature=%s,
        use_knowledge=%s,
        prompt_template_key=%s
    WHERE id=%s
    """
    execute(sql, (model_key, temperature, use_knowledge, prompt_template_key, session_id))



# 获取会话模型配置
def get_session_ai_config(session_id):
    sql = """
    SELECT model_key, temperature,use_knowledge,prompt_template_key
    FROM chat_session
    WHERE id=%s
    """
    rows = fetchall(sql, (session_id,))
    if not rows:
        return None
    return {
        "model_key": rows[0][0],
        "temperature": float(rows[0][1])
        ,"use_knowledge": int(rows[0][2])
        ,"prompt_template_key": rows[0][3]
    }


# 创建新会话
def create_session(
    user_id,
    model_key="qwen3:1.7b",
    temperature=0.5,
    prompt_template_key="default",
    use_knowledge=0
):
    session_id = str(uuid.uuid4())
    sql = """
    INSERT INTO chat_session(
        id, user_id, title,
        model_key, temperature,
        prompt_template_key, use_knowledge,
        create_time
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """
    execute(sql, (
        session_id, user_id, "新会话",
        model_key, temperature,
        prompt_template_key, use_knowledge,
        datetime.now()
    ))
    return session_id



# 会话列表
def get_sessions(user_id):
    sql = """
    SELECT id, title
    FROM chat_session
    WHERE user_id=%s
    ORDER BY create_time DESC
    """
    rows = fetchall(sql, (user_id,))
    return [
        {"id": r[0], "title": r[1]}
        for r in rows
    ]


# 删除会话
def delete_session(session_id):
    execute("DELETE FROM chat_message WHERE session_id=%s", (session_id,))
    execute("DELETE FROM chat_session WHERE id=%s", (session_id,))


# 重命名
def rename_session(session_id, title):
    execute(
        "UPDATE chat_session SET title=%s WHERE id=%s",
        (title, session_id)
    )


# 保存消息
def save_message(session_id, role, content):
    sql = """
    INSERT INTO chat_message(session_id, role, content, create_time)
    VALUES (%s, %s, %s, %s)
    """
    execute(sql, (session_id, role, content, datetime.now()))


# 历史消息
def get_history(session_id):
    sql = """
    SELECT role, content
    FROM chat_message
    WHERE session_id=%s
    ORDER BY create_time
    """
    rows=fetchall(sql, (session_id,))
    return [
        {"role": r[0], "content": r[1]}
        for r in rows
    ]


# 根据日期获取消息数量（忽略时间）
def get_message_count_by_day(session_id, day_str):
    """
    session_id: 会话ID
    day_str: 'YYYY-MM-DD' 格式
    """
    sql = """
    SELECT COUNT(*)
    FROM chat_message
    WHERE session_id=%s AND DATE(create_time) = %s
    """
    return fetchone(sql, (session_id, day_str))[0]

def get_user_chat_contents(user_id):
    """
    获取某用户所有聊天内容（只取用户输入）
    """
    sql = """
    SELECT cm.content
    FROM chat_message cm
    JOIN chat_session cs ON cm.session_id = cs.id
    WHERE cs.user_id = %s AND cm.role = 'user'
    """
    return fetchall(sql, (user_id,))

