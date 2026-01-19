from myapp.dao.chat import *
from datetime import datetime, timedelta
import jieba
from collections import Counter
from myapp.dao.chat import get_user_chat_contents

# 获取每日活跃用户数量的工具函数
def get_daily_active_users(user_id, start_date, end_date):
    """
    返回一个列表，每个元素: {"day": "YYYY-MM-DD", "sessionsCount": N}
    """
    result = []
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = datetime.strptime(end_date, "%Y-%m-%d")

    delta = timedelta(days=1)
    current = start
    while current <= end:
        day_str = current.strftime("%Y-%m-%d")
        sessions = get_sessions(user_id)
        sessions_count = 0
        if sessions:
            sessions_count = sum(get_message_count_by_day(s["id"], day_str) > 0 for s in sessions)
        result.append({"day": day_str, "sessionsCount": sessions_count})
        current += delta
    return result

# 每个 session 的消息数量（按天）
def session_message_stat(user_id, day_str):
    sessions = get_sessions(user_id)
    if not sessions:
        return []

    result = []
    for session in sessions:
        count = get_message_count_by_day(session["id"], day_str)
        if count > 0:
            result.append({
                "name": session.get("title", session["id"]),  # 饼图显示名
                "value": count
            })
    return result




# 简单停用词表
STOPWORDS = {
    "的", "了", "是", "我", "你", "他", "她", "它",
    "我们", "一个", "这个", "那个", "怎么", "什么",
    "为什么", "如何", "可以", "吗", "呢"
}


def generate_wordcloud_data(user_id, limit=50):
    """
    返回 ECharts 词云需要的数据格式
    """

    rows = get_user_chat_contents(user_id)
    words = []
    for row in rows:
        content = row[0]
        segs = jieba.lcut(content)
        for w in segs:
            w = w.strip()
            if len(w) > 1 and w not in STOPWORDS:
                words.append(w)

    counter = Counter(words)

    return [
        {"name": word, "value": count}
        for word, count in counter.most_common(limit)
    ]
