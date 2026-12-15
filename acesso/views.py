from django.shortcuts import render
from alunos.models import RegistroAcesso


def historico_acesso(request):
    # Pega a matrícula digitada na barra de pesquisa
    matricula = request.GET.get('matricula', '').strip()

    # Busca os registros do mais recente para o mais antigo
    registros = RegistroAcesso.objects.all().order_by('-data_hora')

    # Se houver matrícula pesquisada, filtra os registros
    if matricula:
        registros = registros.filter(aluno__matricula=matricula)
    else:
        # Se não houver pesquisa, mostra apenas os 4 últimos
        registros = registros[:4]

    return render(request, 'acesso/historico_acesso.html', {
        'registros': registros,
        'matricula': matricula,
    })