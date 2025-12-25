from django.db import models

# Create your models here.

class Tag(models.Model):
    name = models.CharField(max_length=20, unique=True, db_index=True, verbose_name='Тег')
    
    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'
    def __str__(self):
        return f'#{self.id} "{self.name}"'

class Question(models.Model):
    author = models.ForeignKey('core.Profile', on_delete=models.PROTECT, related_name='questions', verbose_name='Автор')
    title = models.CharField(max_length=100, verbose_name='Заголовок')
    text = models.TextField(max_length=300, verbose_name='Текст')
    created_at = models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='Дата создания')
    is_active = models.BooleanField(default=True, verbose_name='Активно?' )
    tags = models.ManyToManyField(Tag, related_name='questions', blank=True, verbose_name='Теги')
    
    class Meta:
        verbose_name = 'Вопрос'
        verbose_name_plural = 'Вопросы'
    def __str__(self):
        return f'#{self.id} "{self.title}"'
    
    # денормализация лайков вопроса и количества ответов
    question_answers_count = models.PositiveIntegerField(default=0, db_index=True, verbose_name='Количество ответов')
    question_likes_count = models.PositiveIntegerField(default=0, db_index=True, verbose_name='Количество лайков')

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers', verbose_name='Вопрос')
    author = models.ForeignKey('core.Profile', on_delete=models.PROTECT, related_name='answers', verbose_name='Автор')
    text = models.TextField(max_length=300, verbose_name='Текст')
    created_at = models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='Дата создания')
    is_active = models.BooleanField(default=True, verbose_name='Активно?')
    
    class Meta:
        verbose_name = 'Ответ'
        verbose_name_plural = 'Ответы'
    def __str__(self):
        return f'#{self.id} "{self.text}"'
    
    # денормализация лайков ответа
    answer_likes_count = models.PositiveIntegerField(default=0, db_index=True, verbose_name='Количество лайков')

class QuestionLike(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='likes', verbose_name='Вопрос')
    user = models.ForeignKey('core.Profile', on_delete=models.CASCADE, related_name='question_likes', verbose_name='Пользователь')

    class Meta:
        verbose_name = 'Лайк вопроса'
        verbose_name_plural = 'Лайки вопросов'
        constraints = [
            models.UniqueConstraint(fields=['user', 'question'], name='uq_user_question_like')
        ]
    def __str__(self):
        return f'#{self.id}'

class AnswerLike(models.Model):
    answer = models.ForeignKey(Answer, on_delete=models.CASCADE, related_name='likes', verbose_name='Ответ')
    user = models.ForeignKey('core.Profile', on_delete=models.CASCADE, related_name='answer_likes', verbose_name='Пользователь')

    class Meta:
        verbose_name = 'Лайк ответа'
        verbose_name_plural = 'Лайки ответов'
        constraints = [
            models.UniqueConstraint(fields=['user', 'answer'], name='uq_user_answer_like')
        ]
    def __str__(self):
        return f'#{self.id}'