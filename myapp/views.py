import json

from django.http import JsonResponse
from django.shortcuts import render

from myapp.service.auth import *
from myapp.service.face import face_login_service
from myapp.util.ImageUtil import get_image_array
from myapp.util.DataValidateUtil import *
from myapp.service.face import register_face_user
from django.http import StreamingHttpResponse
from myapp.service.chat import *
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime, timedelta
from myapp.service.show import *

# Create your views here.
def index(request):
    return render(request, 'index.html')

# -------------------- auth ---------------------

# 手机号 + 密码登录
def login(request):
    if request.method == 'GET':
        return render(request, 'login.html')

    phone = request.POST.get('phone')
    password = request.POST.get('password')

    success, result = login_service(phone, password)

    if not success:
        return render(request, 'index.html', {
            "message": result
        })

    # 登录成功
    request.session['user_id'] = result[0]
    return render(request, 'index.html', {
        "login_success": True
    })

# 人脸登录
def face_login(request):
    if request.method == 'GET':
        return render(request, 'face_login.html')

    image_array = get_image_array(request)

    success, result = face_login_service(image_array)

    if not success:
        return JsonResponse({"code": 400, "msg": result})

    request.session['user_id'] = result['id']
    return JsonResponse({"code": 200, "msg": "登录成功"})

# 注册
def register(request):
    # 显示注册页面
    if request.method == 'GET':
        return render(request, 'register.html')

    # POST 注册
    if request.method == 'POST':
        data = json.loads(request.body.decode('utf-8'))
        username = data.get('name')
        phone = data.get('phone')
        password = data.get('password')
        age = data.get('age')

        # 1️基础校验（只做简单判断）
        if not all([username, phone, password,age]):
            return render(request, 'register.html', {
                "message": "信息不能为空"
            })

        if not validate_phone(phone):
            return render(request, 'register.html', {
                "message": "手机号格式错误"
            })

        if not validate_password(password):
            return render(request, 'register.html', {
                "message": "密码格式错误"
            })

        # # 2️获取摄像头人脸图像
        image_array = get_image_array(request)
        if image_array is None:
            return render(request, 'register.html', {
                "message": "未获取到人脸图像"
            })

        # 3️调用人脸注册 service
        success, msg = register_face_user(
            image_array=image_array,
            username=username,
            phone=phone,
            password=password,
            age=age
        )

        if not success:
            return render(request, 'register.html', {
                "message": msg
            })

        # 4️注册成功
        return render(request, 'index.html', {
            "register_success": True
        })

# -------------------- chat ---------------------

def chat(request):
    return render(request, 'chat.html')

def chat_new(request):
    user_id = request.session.get("user_id")
    session_id = new_chat(user_id)
    return JsonResponse({"data": {"session_id": session_id}})


def chat_sessions(request):
    user_id = request.session.get("user_id")
    return JsonResponse({"data": list_chats(user_id)})


def chat_history(request):
    session_id = request.GET.get("session_id")
    return JsonResponse({"data": load_history(session_id)})


@csrf_exempt
def chat_delete(request):
    delete_chat(request.POST.get("session_id"))
    return JsonResponse({"code": 200})


@csrf_exempt
def chat_rename(request):
    rename_chat(
        request.POST.get("session_id"),
        request.POST.get("title")
    )
    return JsonResponse({"code": 200})


def chat_stream_view(request):
    q = request.GET.get("q")
    session_id = request.GET.get("session_id")

    return StreamingHttpResponse(
        chat_stream(q, session_id),
        content_type="text/event-stream"
    )


# -------------------- show ---------------------

def show(request):
    return render(request, 'show_daily.html')

def show_message_pie(request):
    return render(request, 'show_message_pie.html')

def show_wordcloud(request):
    return render(request, 'show_wordcloud.html')

# 日活跃用户数量视图
def daily_active_view(request):
    user_id = request.session.get("user_id")
    start_date = request.GET.get("start_time", (datetime.now() - timedelta(days=6)).strftime("%Y-%m-%d"))
    end_date = request.GET.get("end_time", datetime.now().strftime("%Y-%m-%d"))

    data = get_daily_active_users(user_id, start_date, end_date)
    return JsonResponse({"data": data})

# 会话消息数量饼图视图
def session_message_pie_view(request):
    user_id = request.session.get("user_id")
    day = request.GET.get("day", datetime.now().strftime("%Y-%m-%d"))

    data = session_message_stat(user_id, day)
    return JsonResponse({"day": day, "data": data})

# 词云数据视图
def wordcloud_view(request):
    user_id = request.session.get("user_id")
    data = generate_wordcloud_data(user_id)
    return JsonResponse({"data": data})