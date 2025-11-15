from django.db import models
from django.conf import settings

# Create your models here.

User = settings.AUTH_USER_MODEL  # встроенный пользователь Django

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name='Пользователь')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Аватарка')
    description = models.TextField(max_length=100, blank=True, verbose_name='Описание профиля')
    created_at = models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='Дата регистрации')
    
    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
    def __str__(self):
        return f'#{self.id} "{self.user}"'

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, db_index=True, verbose_name='Тег')
    
    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'
    def __str__(self):
        return f'#{self.id} "{self.name}"'

class Question(models.Model):
    author = models.ForeignKey(User, on_delete=models.PROTECT, related_name='questions', verbose_name='Автор')
    title = models.CharField(max_length=100, verbose_name='Заголовок')
    text = models.TextField(verbose_name='Текст')
    created_at = models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='Дата создания')
    is_active = models.BooleanField(default=True, verbose_name='Активно?' )
    tags = models.ManyToManyField(Tag, related_name='questions', blank=True, verbose_name='Теги')
    
    class Meta:
        verbose_name = 'Вопрос'
        verbose_name_plural = 'Вопросы'
    def __str__(self):
        return f'#{self.id} "{self.title}"'

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='answers', verbose_name='Вопрос')
    author = models.ForeignKey(User, on_delete=models.PROTECT, related_name='answers', verbose_name='Автор')
    text = models.TextField(max_length=100, verbose_name='Текст')
    created_at = models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='Дата создания')
    is_active = models.BooleanField(default=True, verbose_name='Активно?')
    
    class Meta:
        verbose_name = 'Ответ'
        verbose_name_plural = 'Ответы'
    def __str__(self):
        return f'#{self.id} "{self.text}"'

class QuestionLike(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='likes', verbose_name='Вопрос')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='question_likes', verbose_name='Пользователь')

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
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='answer_likes', verbose_name='Пользователь')

    class Meta:
        verbose_name = 'Лайк ответа'
        verbose_name_plural = 'Лайки ответов'
        constraints = [
            models.UniqueConstraint(fields=['user', 'answer'], name='uq_user_answer_like')
        ]
    def __str__(self):
        return f'#{self.id}'