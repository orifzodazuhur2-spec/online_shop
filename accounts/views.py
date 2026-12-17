from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        password2 = request.POST.get('password2', '')

        error = None
        if not username or not password:
            error = 'All fields are required'
        elif password != password2:
            error = 'Passwords do not match'
        elif User.objects.filter(username=username).exists():
            error = 'This username is already taken'

        if error:
            return render(request, 'accounts/register.html', {'error': error})

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'accounts/register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if not user:
            return render(request, 'accounts/login.html', {
                'error': 'Wrong password or username',
            })

        login(request, user)
        return redirect('list_product')

    return render(request, 'accounts/login.html')


def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('list_product')
