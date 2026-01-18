# db.py

import pymysql


def get_conn():
    return pymysql.connect(
        host='192.168.204.131',
        user='root',
        password='156569',   # 改成你自己的
        database='rchat',  # 你的数据库名
        charset='utf8mb4'
    )


def execute(sql, params=None):
    """
    用于 INSERT / UPDATE / DELETE
    """
    conn = get_conn()
    cursor = conn.cursor()

    try:
        cursor.execute(sql, params)
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()


def fetchone(sql, params=None):
    """
    查询一条数据
    """
    conn = get_conn()
    cursor = conn.cursor()

    try:
        cursor.execute(sql, params)
        return cursor.fetchone()
    finally:
        cursor.close()
        conn.close()


def fetchall(sql, params=None):
    """
    查询多条数据
    """
    conn = get_conn()
    cursor = conn.cursor()

    try:
        cursor.execute(sql, params)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()
