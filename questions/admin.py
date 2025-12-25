from django.contrib import admin
from questions.models import Tag, Question, Answer, QuestionLike, AnswerLike

# Register your models here.

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'id']
    search_fields = ['name']

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['author', 'title', 'created_at', 'is_active']
    raw_id_fields = ['author']
    
    class AnswerInline(admin.TabularInline):
        model = Answer
    inlines = [AnswerInline]

@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['question', 'author', 'created_at', 'is_active']
    list_filter = ['created_at']
    search_fields = ['author__username']
    raw_id_fields = ['question', 'author']

@admin.register(QuestionLike)
class QuestionLikeAdmin(admin.ModelAdmin):
    list_display = ['question', 'user']
    search_fields = ['user__username']

@admin.register(AnswerLike)
class AnswerLikeAdmin(admin.ModelAdmin):
    list_display = ['answer', 'user']
    search_fields = ['user__username']

