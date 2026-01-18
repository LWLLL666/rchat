from myapp.db import *

# ======================
# 用户查询
# ======================

def get_user_by_phone(phone):
    sql = """
    SELECT id, username, password, phone, age, face_encoded
    FROM user
    WHERE phone = %s
    """
    return fetchone(sql, (phone,))


def get_user_by_id(user_id):
    sql = """
    SELECT id, username, password, phone, age, face_encoded
    FROM user
    WHERE id = %s
    """
    return fetchone(sql, (user_id,))


# ======================
# 用户存在校验
# ======================

def is_phone_exists(phone):
    sql = "SELECT id FROM user WHERE phone = %s"
    return fetchone(sql, (phone,)) is not None


# ======================
# 用户注册
# ======================

def insert_user(user_id,username, password, phone, age=None, face_encoding=None):
    """
    注册用户（create_time 由 MySQL 自动生成）
    """


    sql = """
    INSERT INTO user
    (id, username, password, phone, age, face_encoded)
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    execute(sql, (user_id, username, password, phone, age, face_encoding))

    return user_id


# ======================
# 登录校验
# ======================

def check_password_login(phone, password):
    """
    手机号 + 密码登录
    """
    sql = """
    SELECT id, username
    FROM user
    WHERE phone = %s AND password = %s
    """
    return fetchone(sql, (phone, password))


def get_user_face(phone):
    """
    获取用户人脸特征
    """
    sql = """
    SELECT id, face_encoded
    FROM user
    WHERE phone = %s
    """
    return fetchone(sql, (phone,))

def get_all_face_users():
    """
    查询所有已注册人脸用户
    返回：List[Dict]
    """
    conn = get_conn()
    try:
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        sql = """
        SELECT id, username, phone, age, face_encoded
        FROM user
        WHERE face_encoded IS NOT NULL
        """
        cursor.execute(sql)
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()