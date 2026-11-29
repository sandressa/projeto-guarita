from django import forms
from alunos.models import RegistroAcesso

class RegistroAcessoForm(forms.ModelForm):
    class Meta:
        model = RegistroAcesso
        fields = ['aluno', 'tipo']
    qr_code_token = forms.CharField(
        label="Código do aluno", 
        max_length=100, 
        widget=forms.TextInput(attrs={"placeholder": "Digite ou leia o QR Code", "autofocus": True}))
    
    tipo = forms.ChoiceField(
        label="Tipo de acesso", 
        choices=[('ENTRADA', 'Entrada'), ('SAIDA', 'Saida')])



