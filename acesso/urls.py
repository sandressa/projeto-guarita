from django.shortcuts import render
from alunos.models import RegistroAcesso


def registrar_acesso(request):
    registros = RegistroAcesso.objects.select_related(
        'aluno'
    ).order_by('-data_hora')

    return render(request, 'acesso/registrar_acesso.html', {
        'registros': registros
    })