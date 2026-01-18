import os
from myapp.util.RandomUtil import generate_unique_random
import numpy as np
import cv2
import face_recognition

from myapp.dao.user import *

FACE_DIR = "D:/project/Python/homework/rchat/myapp/static/faces"
THRESHOLD = 0.5

# 提取人脸编码
def extract_face_encoding(image_array):
    rgb = cv2.cvtColor(image_array, cv2.COLOR_BGR2RGB)
    locations = face_recognition.face_locations(rgb)

    if not locations:
        return None

    encodings = face_recognition.face_encodings(rgb, locations)
    return encodings[0]

# 判断人脸是否存在(本地图片)
def is_face_exists(face_encodings):
    for filename in os.listdir(FACE_DIR):  
        img_path = os.path.join(FACE_DIR, filename)
        dir_image=face_recognition.load_image_file(img_path)
        dir_image_rpgb=cv2.cvtColor(dir_image, cv2.COLOR_BGR2RGB)
        dir_locations = face_recognition.face_locations(dir_image_rpgb)
        dir_encodings=face_recognition.face_encodings(dir_image_rpgb,dir_locations)
        distance = np.linalg.norm(dir_encodings[0] - face_encodings[0])
        if distance<0.5:
            info=get_user_by_id(os.path.splitext(filename)[0])
            return False
        return True
# 注册人脸用户
def register_face_user(image_array, username, phone, password, age):
    image_rgb = cv2.cvtColor(image_array, cv2.COLOR_BGR2RGB)
    encoding = extract_face_encoding(image_rgb)
    if encoding is None:
        return False, "未检测到人脸"

    if is_face_exists(encoding):
        return False, "该人脸已注册"

    user_id = generate_unique_random(10000,99999)
    face_path = os.path.join(FACE_DIR, f"{user_id}.jpg")

    cv2.imwrite(face_path, image_array)

    insert_user(
        user_id=user_id,
        username=username,
        password=password,
        phone=phone,
        age=age,
        face_encoding=encoding.tobytes()
    )

    return True, "人脸注册成功"

# 登录人脸用户
def face_login_service(image_array):
    rgb = cv2.cvtColor(image_array, cv2.COLOR_BGR2RGB)
    encoding = extract_face_encoding(rgb)
    if encoding is None:
        return False, "未检测到人脸"

    users = get_all_face_users()

    for user in users:
        db_encoding = np.frombuffer(user['face_encoded'], dtype=np.float64)
        distance = np.linalg.norm(db_encoding - encoding)

        if distance < THRESHOLD:
            return True, user

    return False, "人脸匹配失败"
