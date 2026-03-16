from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Forum, Topic, Post, Reaction
from .forms import TopicForm, PostForm, RegisterForm


def forum_list(request):
    """Главная страница — список всех форумов"""
    forums = Forum.objects.all()
    return render(request, 'forum/forum_list.html', {'forums': forums})


def topic_list(request, forum_id):
    """Список тем внутри выбранного форума"""
    forum = get_object_or_404(Forum, pk=forum_id)
    topics = Topic.objects.filter(forum=forum).order_by('-created_at')
    
    paginator = Paginator(topics, 10)  # 10 тем на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'forum/topic_list.html', {
        'forum': forum,
        'page_obj': page_obj,
    })


@login_required
def create_topic(request, forum_id):
    """Создание новой темы в форуме"""
    forum = get_object_or_404(Forum, pk=forum_id)
    
    if request.method == 'POST':
        form = TopicForm(request.POST)
        if form.is_valid():
            topic = form.save(commit=False)
            topic.forum = forum
            topic.creator = request.user
            topic.save()
            messages.success(request, 'Тема успешно создана! 🐱')
            return redirect('topic_list', forum_id=forum.id)
    else:
        form = TopicForm()
    
    return render(request, 'forum/create_topic.html', {
        'form': form,
        'forum': forum,
    })


def post_list(request, topic_id):
    """Список сообщений внутри темы"""
    topic = get_object_or_404(Topic, pk=topic_id)
    posts = Post.objects.filter(topic=topic).order_by('created_at')
    
    # Подсчёт реакций для каждого поста
    for post in posts:
        post.reaction_counts = {
            'like': post.reactions.filter(reaction_type='like').count(),
            'heart': post.reactions.filter(reaction_type='heart').count(),
            'fire': post.reactions.filter(reaction_type='fire').count(),
            'laugh': post.reactions.filter(reaction_type='laugh').count(),
            'sad': post.reactions.filter(reaction_type='sad').count(),
        }
    
    paginator = Paginator(posts, 15)  # 15 постов на страницу
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'forum/post_list.html', {
        'topic': topic,
        'page_obj': page_obj,
    })


@login_required
def create_post(request, topic_id):
    """Добавление нового сообщения в тему с возможностью прикрепить фото"""
    topic = get_object_or_404(Topic, pk=topic_id)
    
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)  # request.FILES для картинки
        if form.is_valid():
            post = form.save(commit=False)
            post.topic = topic
            post.author = request.user
            post.save()
            messages.success(request, 'Пост успешно добавлен! 🐾')
            return redirect('post_list', topic_id=topic.id)
    else:
        form = PostForm()
    
    return render(request, 'forum/create_post.html', {
        'form': form,
        'topic': topic,
    })


@login_required
def add_reaction(request, post_id):
    """Добавление/удаление реакции под постом"""
    post = get_object_or_404(Post, pk=post_id)
    reaction_type = request.POST.get('reaction_type')
    
    if reaction_type in dict(Reaction.REACTION_TYPES):
        # Удаляем предыдущую реакцию этого типа от этого пользователя
        Reaction.objects.filter(
            post=post,
            user=request.user,
            reaction_type=reaction_type
        ).delete()
        
        # Добавляем новую реакцию
        Reaction.objects.create(
            post=post,
            user=request.user,
            reaction_type=reaction_type
        )
    
    return redirect('post_list', topic_id=post.topic.id)


def register(request):
    """Регистрация нового пользователя"""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Регистрация успешна! Добро пожаловать! 🐱')
            return redirect('forum_list')
    else:
        form = RegisterForm()
    
    return render(request, 'forum/register.html', {'form': form})