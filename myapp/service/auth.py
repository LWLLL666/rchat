from myapp.dao.user import get_user_by_phone
from myapp.util.DataValidateUtil import *


def login_service(phone, password):
    # 1. 参数校验
    if not phone or not password:
        return False, "手机号或密码不能为空"

    if not validate_phone(phone):
        return False, "手机号格式错误"

    if not validate_password(password):
        return False, "密码格式错误"

    # 2. 查询用户
    user=get_user_by_phone(phone)
    if not user:
        return False, "用户不存在"

    # 3. 校验密码
    if user[2] != password:
        return False, "密码错误"

    return True, user



