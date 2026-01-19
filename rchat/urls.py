"""
URL configuration for rchat project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),        # 首页

    path('login/', views.login),
    path('face_login/', views.face_login),
    path('register/', views.register),

    path('chat/', views.chat),
    path("chat/new/", views.chat_new),
    path("chat/sessions/", views.chat_sessions),
    path("chat/history/", views.chat_history),
    path("chat/delete/", views.chat_delete),
    path("chat/rename/", views.chat_rename),
    path("chat/stream/", views.chat_stream_view),
    path("chat/model/config/", views.chat_model_config),
    path("chat/prompt/config/", views.chat_prompt_config),

    path('show/', views.show, name='show'),
    path('show-message-pie/', views.show_message_pie, name='show_message_pie'),
    path('show-wordcloud/', views.show_wordcloud, name='show_wordcloud'),
    path('daily-active/', views.daily_active_view, name='daily_active_view'),
    path("session-message-pie/", views.session_message_pie_view, name="session_message_pie"),
    path("wordcloud/", views.wordcloud_view, name="wordcloud"),

]
