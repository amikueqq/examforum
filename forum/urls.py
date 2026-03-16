from django.urls import path
from . import views

urlpatterns = [
    path('', views.forum_list, name='forum_list'),
    
    # Просмотр списка тем в форуме
    path('forum/<int:forum_id>/', views.topic_list, name='topic_list'),
    
    # Создание новой темы
    path('forum/<int:forum_id>/create_topic/', views.create_topic, name='create_topic'),
    
    # Просмотр списка постов в теме
    path('topic/<int:topic_id>/', views.post_list, name='post_list'),
    
    # Создание нового поста (сообщения)
    path('topic/<int:topic_id>/create_post/', views.create_post, name='create_post'),
    
    # Добавление реакции на пост
    path('post/<int:post_id>/react/', views.add_reaction, name='add_reaction'),
    
    # Регистрация
    path('register/', views.register, name='register'),
]