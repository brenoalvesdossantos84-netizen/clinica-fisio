from django import forms
from .models import Paciente

class PacienteForm(forms.ModelForm):
    class   Meta:
        model = Paciente
        fields = [
            'nome_completo',
            'cpf',
            'data_nascimento',
            'telefone',
            'email',
            'endereco',
            'observacoes',
            'status',
        ]