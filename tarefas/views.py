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

from rest_framework import viewsets
from .models import Tarefa
from .serializers import TarefaSerializer

class TarefaViewSet(viewsets.ModelViewSet):
    queryset = Tarefa.objects.all()
    serializer_class = TarefaSerializer

from .models import Categoria
from .serializers import CategoriaSerializer

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
