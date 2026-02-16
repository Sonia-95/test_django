from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def home(request):
    return render(request, 'cadastro/home.html')

def pagina_login(request):
    if(request.method == 'POST'):
        num_matricula = request.POST['matricula']
        senha_matricula = request.POST['senha']
        usuario = authenticate(request, username= num_matricula, password=senha_matricula)

        if usuario is not None:
            login(request, usuario)
            return redirect('home')
        else:
            messages.error(request, "Usuário ou Senha Inválido")
    return render(request, 'cadastro/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def registro_view(request):
    if request.method == "POST":
        matricula = request.POST['username']
        senha = request.POST['password']
        confirmacao = request.POST['password2']
        if not matricula or not senha or not confirmacao:
            messages.error(request, 'Preencha todos os campos!')
        elif senha != confirmacao:
            messages.error(request, 'Senhas não conferem')
        elif User.objects.filter(username = matricula).exists():
            messages.error(request, 'Usuário já existe!')
        else:
            User.objects.create_user(username=matricula, password=senha)
            messages.success(request, 'Conta criada com sucesso!')
            return redirect('login')
    return render(request, 'cadastro/registro.html')
