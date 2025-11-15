from django.urls import path
from core.views import register, login, settings

app_name = 'core'

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', login, name='login'),
    path('settings/', settings, name='settings'),
]
