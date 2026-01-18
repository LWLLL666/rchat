import re

# ========================
# 基础校验
# ========================

def is_not_empty(value):
    """非空校验"""
    return value is not None and str(value).strip() != ""


# ========================
# 手机号校验
# ========================

def validate_phone(phone):
    """
    手机号校验（中国大陆）
    11位数字，以1开头
    """
    if not is_not_empty(phone):
        return False
    return bool(re.fullmatch(r'^1[3-9]\d{9}$', phone))


# ========================
# 密码校验
# ========================

def validate_password(password):
    """
    密码格式校验：
    - 6~20位
    - 必须包含字母和数字
    """
    if not is_not_empty(password):
        return False

    if len(password) < 6 or len(password) > 20:
        return False

    has_letter = re.search(r'[a-zA-Z]', password)
    has_digit = re.search(r'\d', password)

    return bool(has_letter and has_digit)


# ========================
# 年龄校验
# ========================

def validate_age(age):
    """
    年龄校验：
    - 必须是数字
    - 1~120
    """
    if not is_not_empty(age):
        return False

    if not str(age).isdigit():
        return False

    age = int(age)
    return 1 <= age <= 120


# ========================
# 用户名校验
# ========================

def validate_username(name):
    """
    用户名校验：
    - 2~20位
    - 中文 / 字母 / 数字
    """
    if not is_not_empty(name):
        return False

    return bool(re.fullmatch(r'^[\u4e00-\u9fa5a-zA-Z0-9]{2,20}$', name))


# ========================
# 统一注册数据校验
# ========================

def validate_register_data(name, age, phone, password):
    """
    注册数据整体校验
    返回 (True, "") 或 (False, 错误信息)
    """
    if not validate_username(name):
        return False, "用户名格式不正确"

    if not validate_age(age):
        return False, "年龄格式错误"

    if not validate_phone(phone):
        return False, "手机号格式错误"

    if not validate_password(password):
        return False, "密码格式错误（6-20位，包含字母和数字）"

    return True, ""
