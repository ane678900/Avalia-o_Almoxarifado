from django.shortcuts import render, redirect, get_object_or_404
from .models import Instituicao, Funcionario
from .forms import InstituicaoForm, FuncionarioForm


def inicio(request):
    return render(request, 'inicio.html')

# INSTITUIÇÃO
def listar_instituicoes(request):
    instituicoes = Instituicao.objects.all()
    return render(request, "instituicao/listar.html", {"instituicoes": instituicoes})

def criar_instituicao(request):
    if request.method == "POST":
        form = InstituicaoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("listar_instituicoes")
    else:
        form = InstituicaoForm()
    return render(request, "instituicao/form.html", {"form": form})

def editar_instituicao(request, pk):
    instituicao = get_object_or_404(Instituicao, pk=pk)
    if request.method == "POST":
        form = InstituicaoForm(request.POST, instance=instituicao)
        if form.is_valid():
            form.save()
            return redirect("listar_instituicoes")
    else:
        form = InstituicaoForm(instance=instituicao)
    return render(request, "instituicao/form.html", {"form": form})

def excluir_instituicao(request, pk):
    instituicao = get_object_or_404(Instituicao, pk=pk)
    instituicao.delete()
    return redirect("listar_instituicoes")


# FUNCIONÁRIO
def listar_funcionarios(request):
    funcionarios = Funcionario.objects.all()
    return render(request, "funcionario/listar.html", {"funcionarios": funcionarios})

def criar_funcionario(request):
    if request.method == "POST":
        form = FuncionarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("listar_funcionarios")
    else:
        form = FuncionarioForm()
    return render(request, "funcionario/form.html", {"form": form})

def editar_funcionario(request, pk):
    funcionario = get_object_or_404(Funcionario, pk=pk)
    if request.method == "POST":
        form = FuncionarioForm(request.POST, instance=funcionario)
        if form.is_valid():
            form.save()
            return redirect("listar_funcionarios")
    else:
        form = FuncionarioForm(instance=funcionario)
    return render(request, "funcionario/form.html", {"form": form})

def excluir_funcionario(request, pk):
    funcionario = get_object_or_404(Funcionario, pk=pk)
    funcionario.delete()
    return redirect("listar_funcionarios")
