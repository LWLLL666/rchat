from myapp.db import *

# 中医药材搜索
def search_herb(keyword):
    sql = """
    SELECT name, effect, usage, taboo
    FROM tcm_herb
    WHERE name LIKE %s OR effect LIKE %s
    LIMIT 3
    """
    kw = f"%{keyword}%"
    return fetchall(sql, (kw, kw))
