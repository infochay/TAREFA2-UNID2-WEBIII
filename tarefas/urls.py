from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TarefaViewSet, CategoriaViewSet
from . import views

router = DefaultRouter()
router.register(r'tarefas', TarefaViewSet)
router.register(r'categorias', CategoriaViewSet)

urlpatterns = [
    path('', views.index, name='index'),
    path('problema/', views.problema, name='problema'),
    path('solucao/', views.solucao, name='solucao'),
    path('autor/', views.autor, name='autor'),
    path('api/', include(router.urls)),
]


