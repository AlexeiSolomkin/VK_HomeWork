from django.urls import path
from core.views import signup, login_view, logout_view, profile_edit

app_name = 'core'

urlpatterns = [
    path('signup/', signup, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/edit/', profile_edit, name='profile_edit'),
]
