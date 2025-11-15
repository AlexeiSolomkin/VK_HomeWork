from django.contrib import admin

from questions.models import Profile, Tag, Question, Answer, QuestionLike, AnswerLike
# Register your models here.

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']
    list_filter = ['user']
    search_fields = ['user__username']
    raw_id_fields = ['user']

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']
    list_filter = ['name']
    search_fields = ['name']

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['author', 'title', 'created_at', 'is_active']
    list_filter = ['author', 'created_at']
    search_fields = ['author__username']
    raw_id_fields = ['author']

@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['question', 'author', 'created_at', 'is_active']
    list_filter = ['author', 'created_at']
    search_fields = ['author__username']
    raw_id_fields = ['question', 'author']

@admin.register(QuestionLike)
class QuestionLikeAdmin(admin.ModelAdmin):
    list_display = ['question', 'user']
    list_filter = ['question', 'user']
    search_fields = ['user__username']

@admin.register(AnswerLike)
class AnswerLikeAdmin(admin.ModelAdmin):
    list_display = ['answer', 'user']
    list_filter = ['answer', 'user']
    search_fields = ['user__username']

