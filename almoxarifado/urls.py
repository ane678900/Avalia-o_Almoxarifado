from django.urls import path
from . import views

urlpatterns = [
    # Página inicial do app Almoxarifado (opcional)
    path('', views.inicio, name='inicio'),

    # Instituições
    path('instituicoes/', views.listar_instituicoes, name='listar_instituicoes'),
    path('instituicoes/criar/', views.criar_instituicao, name='criar_instituicao'),
    path('instituicoes/editar/<int:pk>/', views.editar_instituicao, name='editar_instituicao'),
    path('instituicoes/excluir/<int:pk>/', views.excluir_instituicao, name='excluir_instituicao'),

    # Funcionários
    path('funcionarios/', views.listar_funcionarios, name='listar_funcionarios'),
    path('funcionarios/criar/', views.criar_funcionario, name='criar_funcionario'),
    path('funcionarios/editar/<int:pk>/', views.editar_funcionario, name='editar_funcionario'),
    path('funcionarios/excluir/<int:pk>/', views.excluir_funcionario, name='excluir_funcionario'),
]
