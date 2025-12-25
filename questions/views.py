from django.shortcuts import render, get_object_or_404

from django.http import HttpResponse
from django.http import Http404
from django.core.paginator import Paginator
from django.db.models import Count, Prefetch
from .models import Question, Tag
from core.models import Profile
# Create your views here.

def paginate(request, qs, per_page=10, page_param='page'):
    paginator = Paginator(qs, per_page)
    return paginator.get_page(request.GET.get(page_param))

PER_PAGE = 10

def index(request): # новые вопросы(по дате)
    qs = (Question.objects
          .select_related('author', 'author__user')
          .only('author__user__username', 'author__avatar', 'title', 'created_at', 'text', 'id', 'question_answers_count', 'question_likes_count')
          .prefetch_related('tags')
          .order_by('-created_at'))
    page_obj = paginate(request, qs, per_page=PER_PAGE)
    return render(request, 'questions/index.html', context={"questions_page": page_obj})

def top_questions(request): # Лучшие вопросы (по кол-ву лайков)
    qs = (Question.objects
          .select_related('author')
          .only('author__user__username', 'author__avatar', 'title', 'created_at', 'text', 'id', 'question_answers_count', 'question_likes_count')
          .prefetch_related('tags')
          .order_by('-question_likes_count'))
    page_obj = paginate(request, qs, per_page=PER_PAGE)
    return render(request, 'questions/top_questions.html', context={'questions_page': page_obj})

def new_question(request): # новый вопрос
    return render(request, 'questions/new_question.html')

def questions_by_tag(request, tag): # вопросы по тегу
    tag_obj = get_object_or_404(Tag, name__iexact=tag)
    qs = (Question.objects
          .filter(tags=tag_obj)
          .select_related('author')
          .prefetch_related('tags')
          .annotate(likes_count=Count('likes', distinct=True), answers_count=Count('answers', distinct=True),)
          .order_by('-created_at'))
    page_obj = paginate(request, qs, per_page=PER_PAGE)
    return render(request, 'questions/tag.html', context={'tag': tag_obj.name, 'questions_page': page_obj})

def question_detail(request, pk): # страница одного вопроса + список ответов
    q = get_object_or_404(Question.objects
          .select_related('author', 'author__user')
          .prefetch_related('tags')
          ,pk=pk)
    # пагинация ответов
    answers_qs = q.answers.select_related('author', 'author__user').order_by('created_at')
    answers_page = paginate(request, answers_qs, per_page=20, page_param='apage')
    return render(request, 'questions/question.html', context={'question': q, 'answers_page': answers_page,})

def profile(request, profile): # страница пользователя
    return render(request, 'questions/profile.html')