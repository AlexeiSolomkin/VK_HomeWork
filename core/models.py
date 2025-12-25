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
