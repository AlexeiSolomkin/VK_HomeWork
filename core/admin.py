from django.contrib import admin
from core.models import Profile
from questions.models import Question

# Register your models here.

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'created_at']
    search_fields = ['user__username']
    raw_id_fields = ['user']
    
    class QuestionInline(admin.TabularInline):
        model = Question
    inlines = [QuestionInline]
