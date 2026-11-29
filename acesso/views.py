
from django.shortcuts import render, redirect
from alunos.models import RegistroAcesso
from .forms import RegistroAcessoForm


def registrar_acesso(request):

    mensagem = None

    if request.method == 'POST':

        codigo_qr = request.POST.get('codigo_qr')

        if codigo_qr:
            from alunos.models import Aluno

            try:
                aluno = Aluno.objects.get(
                    qrcode_token=codigo_qr.strip().upper()
                )

                if not aluno.ativo:
                    mensagem = 'Aluno inativo. Acesso negado.'

                else:
                    ultimo_registro = RegistroAcesso.objects.filter(
                        aluno=aluno
                    ).order_by('-data_hora').first()

                    if ultimo_registro and ultimo_registro.tipo == 'ENTRADA':
                        tipo = 'SAIDA'
                    else:
                        tipo = 'ENTRADA'

                    RegistroAcesso.objects.create(
                        aluno=aluno,
                        tipo=tipo
                    )

                    mensagem = f'{tipo} registrada com sucesso para {aluno.nome}!'

            except Aluno.DoesNotExist:
                mensagem = 'QR Code não encontrado.'

        else:
            mensagem = 'Informe o código QR.'

    registros = RegistroAcesso.objects.select_related(
        'aluno'
    ).order_by('-data_hora')

    return render(request, 'acesso/registrar_acesso.html', {
        'registros': registros,
        'mensagem': mensagem
    })
