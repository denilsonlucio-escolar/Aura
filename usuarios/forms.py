
from django import forms


class CadastroForm(forms.Form):
    nome = forms.CharField(required=True)
    sobrenome = forms.CharField(required=True)
    username = forms.CharField(required=True)
    email = forms.EmailField(required=True)
    password = forms.CharField(
        widget=forms.PasswordInput,
        required=True
    )


class UsuarioForm(forms.Form):
    username = forms.CharField()
    email = forms.EmailField()

    nome = forms.CharField()
    sobrenome = forms.CharField()

    cpf = forms.CharField(required=False)
    telefone = forms.CharField(required=False)
    sexo = forms.CharField(required=False)

    dia = forms.CharField(required=False)
    mes = forms.CharField(required=False)
    ano = forms.CharField(required=False)

    cep = forms.CharField(required=False)
    estado = forms.CharField(required=False)
    cidade = forms.CharField(required=False)
    bairro = forms.CharField(required=False)
    rua = forms.CharField(required=False)
    numero = forms.CharField(required=False)
    complemento = forms.CharField(required=False)

    is_staff = forms.BooleanField(
        required=False,
        label='Permissão de administrador',
        widget=forms.CheckboxInput()
    )