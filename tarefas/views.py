from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Tarefa

def index(request):
    tarefas = Tarefa.objects.all()
    return render(request, 'index.html', {'tarefas': tarefas})

def problema(request):
    return render(request, 'problema.html')

def solucao(request):
    return render(request, 'solucao.html')

def autor(request):
    return render(request, 'autor.html')
