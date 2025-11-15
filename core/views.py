from django.shortcuts import render

from django.http import HttpResponse
from django.http import Http404
from django.core.paginator import Paginator
# Create your views here.

def register(request, *args, **kwargs):
    return render(request, 'core/register.html')

def login(request, *args, **kwargs):
    return render(request, 'core/login.html')

def settings(request, *args, **kwargs):
    return render(request, 'core/settings.html')