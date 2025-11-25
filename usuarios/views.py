from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def cadastro(request):
    if request.method == "POST":
        username = request.POST['username']
        senha = request.POST['senha']

        if User.objects.filter(username=username).exists():
            return render(request, 'cadastro.html', {'erro': 'Usuário já existe!'})

        User.objects.create_user(username=username, password=senha)
        return redirect('login')

    return render(request, 'cadastro.html')


def login_usuario(request):
    if request.method == "POST":
        username = request.POST['username']
        senha = request.POST['senha']

        user = authenticate(request, username=username, password=senha)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'erro': 'Usuário ou senha inválidos!'})

    return render(request, 'login.html')


def logout_usuario(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


# Create your views here.
