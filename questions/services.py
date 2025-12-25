# для подсчета лайков и изменения их кол-ва в базе данных при лайке
from django.db import transaction
from django.db.models import F,Count, OuterRef, Subquery, IntegerField
from .models import Question, QuestionLike, Answer, AnswerLike
from django.db.models.functions import Coalesce

@transaction.atomic
def recalc_questions_content() -> int:
    
    #сколько лайков у каждого вопроса
    count_of_likes_sq = (
        QuestionLike.objects
        .filter(question_id=OuterRef('pk'))
        .order_by()
        .values('question_id')
        .annotate(c = Count('id'))
        .values('c') [:1]
    )

    #сколько ответов у каждого вопроса
    count_of_answers_sq = (
        Answer.objects
        .filter(question_id=OuterRef('pk'))
        .order_by()
        .values('question_id')
        .annotate(c = Count('id'))
        .values('c') [:1]
    )

    updated = Question.objects.update(
        question_likes_count=Coalesce(Subquery(count_of_likes_sq, output_field=IntegerField()), 0),
        question_answers_count=Coalesce(Subquery(count_of_answers_sq, output_field=IntegerField()), 0),
    )
    return updated  # сколько строк обновили

@transaction.atomic
def recalc_answer_likes() -> int:
    likes_sq = (
        AnswerLike.objects
        .filter(answer_id=OuterRef('pk'))
        .order_by()
        .values('answer_id')
        .annotate(c=Count('id'))
        .values('c')[:1]
    )
    updated = Answer.objects.update(
        answer_likes_count=Coalesce(Subquery(likes_sq, output_field=IntegerField()), 0),
    )
    return updated

# @transaction.atomic
# def like_question(profile_id: int, question_id: int) -> bool:
#     like, created = QuestionLike.objects.get_or_create(
#         profile_id=profile_id, question_id=question_id
#     )
#     if created:
#         Question.objects.filter(pk=question_id).update(
#             likes_count=F('likes_count') + 1
#         )
#     return created  # True если реально поставили лайк

# @transaction.atomic
# def unlike_question(profile_id: int, question_id: int) -> bool:
#     deleted, _ = QuestionLike.objects.filter(
#         profile_id=profile_id, question_id=question_id
#     ).delete()
#     if deleted:
#         Question.objects.filter(pk=question_id).update(
#             likes_count=F('likes_count') - deleted
#         )
#     return bool(deleted)