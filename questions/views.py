from django.shortcuts import render, get_object_or_404

from django.http import HttpResponse
from django.http import Http404
from django.core.paginator import Paginator
from django.db.models import Count
from .models import Question, Tag
# Create your views here.

# QUESTIONS = [
#     {
#         "id": 1,
#         "question": "How to build a moon park 11111111111111",
#         "answer_count": 1,
#         "rating" : 222,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 1",
#         "tags": ["black-jack 1", "bender 2"]
#     },
#     {
#         "id": 2,
#         "question": "How to build a moon park 2",
#         "answer_count": 6,
#         "rating" : 17,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 2",
#         "tags": ["bender"]
#     },
#     {
#         "id": 3,
#         "question": "How to build a moon park 3",
#         "answer_count": 5,
#         "rating" : 5,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 3",
#         "tags": ["mySQL"]
#     },
#     {
#         "id": 4,
#         "question": "How to build a moon park 4",
#         "answer_count": 4,
#         "rating" : 9,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 4",
#         "tags": ["black-jack 7"]
#     },
#     {
#         "id": 5,
#         "question": "How to build a moon park 5",
#         "answer_count": 3,
#         "rating" : 7,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 5",
#         "tags": ["perl"]
#     },
#     {
#         "id": 6,
#         "question": "How to build a moon park 1",
#         "answer_count": 1,
#         "rating" : 52,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 1",
#         "tags": ["perl"]
#     },
#     {
#         "id": 7,
#         "question": "How to build a moon park 2",
#         "answer_count": 6,
#         "rating" : 21,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 2",
#         "tags": ["bender"]
#     },
#     {
#         "id": 8,
#         "question": "How to build a moon park 3",
#         "answer_count": 5,
#         "rating" : 11,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 3",
#         "tags": ["mail.Ru"]
#     },
#     {
#         "id": 9,
#         "question": "How to build a moon park 4",
#         "answer_count": 4,
#         "rating" : 21,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 4",
#         "tags": ["django"]
#     },
#     {
#         "id": 10,
#         "question": "How to build a moon park 5",
#         "answer_count": 3,
#         "rating" : 56,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 5",
#         "tags": ["perl"]
#     },
#     {
#         "id": 11,
#         "question": "How to build a moon park 1",
#         "answer_count": 1,
#         "rating" : 31,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 1",
#         "tags": ["mySQL"]
#     },
#     {
#         "id": 12,
#         "question": "How to build a moon park 2",
#         "answer_count": 6,
#         "rating" : 3,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 2",
#         "tags": ["technoPark"]
#     },
#     {
#         "id": 13,
#         "question": "How to build a moon park 3",
#         "answer_count": 5,
#         "rating" : 1,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 3",
#         "tags": ["black-jack"]
#     },
#     {
#         "id": 14,
#         "question": "How to build a moon park 4",
#         "answer_count": 4,
#         "rating" : 12,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 4",
#         "tags": ["perl"]
#     },
#     {
#         "id": 15,
#         "question": "How to build a moon park 5",
#         "answer_count": 3,
#         "rating" : 23,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 5",
#         "tags": ["python"]
#     },
#     {
#         "id": 16,
#         "question": "How to build a moon park 1",
#         "answer_count": 1,
#         "rating" : 5,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 1",
#         "tags": ["black-jack 1", "bender 2"]
#     },
#     {
#         "id": 17,
#         "question": "How to build a moon park 2",
#         "answer_count": 6,
#         "rating" : 3,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 2",
#         "tags": ["perl"]
#     },
#     {
#         "id": 18,
#         "question": "How to build a moon park 3",
#         "answer_count": 5,
#         "rating" : 2,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 3",
#         "tags": ["perl"]
#     },
#     {
#         "id": 19,
#         "question": "How to build a moon park 4",
#         "answer_count": 4,
#         "rating" : 1,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 4",
#         "tags": ["bender"]
#     },
#     {
#         "id": 20,
#         "question": "How to build a moon park 5",
#         "answer_count": 3,
#         "rating" : 21,
#         "avatar": "/static/questions/img/user_avatar.png",
#         "answer": "Guys, I have trouble with a moon park. Can't find the black-jack... 5",
#         "tags": ["black-jack 9", "bender 10"]
#     },
# ]


def paginate(request, qs, per_page=10, page_param='page'):
    paginator = Paginator(qs, per_page)
    return paginator.get_page(request.GET.get(page_param))

PER_PAGE = 5

def index(request): # новые вопросы(по дате)
    qs = (Question.objects.select_related('author').prefetch_related('tags').order_by('-created_at'))
    page_obj = paginate(request, qs, per_page=PER_PAGE)
    return render(request, 'questions/index.html', context={"questions_page": page_obj})

def top_questions(request, *args, **kwargs): # Лучшие вопросы
    qs = (Question.objects.select_related('author').prefetch_related('tags').annotate(likes_count=Count('likes', distinct=True), answers_count=Count('answers', distinct=True),).order_by('-likes_count', '-created_at'))
    page_obj = paginate(request, qs, per_page=PER_PAGE)
    return render(request, 'questions/top_questions.html', context={'questions_page': page_obj})

def new_question(request, *args, **kwargs): # новый вопрос
    return render(request, 'questions/new_question.html')

def questions_by_tag(request, tag): # вопросы по тегу
    tag_obj = get_object_or_404(Tag, name__iexact=tag)
    qs = (Question.objects.filter(tags=tag_obj).select_related('author').prefetch_related('tags').annotate(likes_count=Count('likes', distinct=True), answers_count=Count('answers', distinct=True),).order_by('-created_at'))
    page_obj = paginate(request, qs, per_page=PER_PAGE)
    return render(request, 'questions/tag.html', {'tag': tag_obj.name, 'questions_page': page_obj})

def question_detail(request, pk): # страница одного вопроса + список ответов
    q = get_object_or_404(Question.objects.select_related('author').prefetch_related('tags'),pk=pk
    )
    # пагинация ответов
    answers_qs = q.answers.select_related('author').order_by('created_at')
    answers_page = paginate(request, answers_qs, per_page=20, page_param='apage')
    return render(request, 'questions/question.html', {'question': q, 'answers_page': answers_page,})