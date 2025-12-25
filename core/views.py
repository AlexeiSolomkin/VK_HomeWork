from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.urls import reverse
from core.models import Profile
from django import forms

User = get_user_model()

# --- Формы ---

class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('username', 'email')

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ('avatar', 'description')

# --- Вьюхи ---

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            # создаём профиль
            Profile.objects.create(user=user)
            auth_login(request, user)
            messages.success(request, 'Регистрация успешна')
            return redirect('questions:index')
    else:
        form = SignupForm()
    return render(request, 'core/signup.html', {'form': form})

def login_view(request):
    # поддерживаем ?continue=<url> (если нет — остаёмся на текущей или идём на главную)
    next_url = (
        request.GET.get('continue')
        or request.POST.get('next')
        or request.META.get('HTTP_REFERER')
        or reverse('questions:index')
    )
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect(next_url)
        messages.error(request, 'Неверный логин или пароль')
    else:
        form = AuthenticationForm(request)
    return render(request, 'core/login.html', {'form': form, 'next': next_url})

def logout_view(request):
    # остаёмся на текущей странице после выхода
    next_url = request.GET.get('continue') or request.META.get('HTTP_REFERER') or reverse('questions:index')
    auth_logout(request)
    return redirect(next_url)

@login_required
def profile_edit(request):
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Профиль обновлён')
            return redirect(request.path)
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileForm(instance=request.user.profile)
    return render(request, 'core/profile_edit.html', {'u_form': u_form, 'p_form': p_form})
