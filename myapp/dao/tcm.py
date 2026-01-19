# myapp/dao/tcm_herb.py
from myapp.db import fetchall, fetchone


def search_herb_by_keyword(keyword, limit=5):
    """
    根据关键词搜索中药（名称 / 别名 / 功效 / 主治）
    """
    sql = """
    SELECT
        name,
        alias,
        nature,
        meridian,
        effects,
        indications,
        usage_method,
        contraindications,
        description
    FROM tcm_herb
    WHERE
        name LIKE %s
        OR alias LIKE %s
        OR effects LIKE %s
        OR indications LIKE %s
    LIMIT %s
    """
    like = f"%{keyword}%"
    return fetchall(sql, (like, like, like, like, limit))


def get_herb_by_name(name):
    """
    精确查询单味中药
    """
    sql = """
    SELECT
        name,
        alias,
        nature,
        meridian,
        effects,
        indications,
        usage_method,
        contraindications,
        description
    FROM tcm_herb
    WHERE name=%s
    """
    return fetchone(sql, (name,))
