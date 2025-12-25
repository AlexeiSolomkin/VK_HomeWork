from django.urls import path

from questions.views import index, top_questions, new_question, question_detail, questions_by_tag, profile

app_name = 'questions'

urlpatterns = [
    path('', index, name='index'),
    path('top/', top_questions, name='top-questions'),
    path('new_question/', new_question, name='new-question'),
    path('<int:pk>/', question_detail, name='single-question'),
    path('tag/<str:tag>/', questions_by_tag, name='tag'),
    path('profile/<str:profile>/', profile, name='profile'),
]
