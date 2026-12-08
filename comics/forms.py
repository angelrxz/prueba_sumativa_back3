from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Reserva

def rut_es_valido(rut):
    """Revisa el formato (12.345.678-5) y el dígito verificador del RUT."""
    rut = rut.replace('.', '').replace(' ', '').upper()
    if '-' not in rut:
        return False

    cuerpo, dv = rut.split('-', 1)
    if not cuerpo.isdigit() or len(dv) != 1:
        return False

    # Algoritmo módulo 11: se multiplica cada dígito (de derecha a izquierda)
    # por 2, 3, 4, 5, 6, 7 y se vuelve a empezar en 2
    suma = 0
    multiplicador = 2
    for digito in reversed(cuerpo):
        suma += int(digito) * multiplicador
        multiplicador += 1
        if multiplicador > 7:
            multiplicador = 2

    resto = 11 - (suma % 11)
    if resto == 11:
        dv_esperado = '0'
    elif resto == 10:
        dv_esperado = 'K'
    else:
        dv_esperado = str(resto)

    return dv == dv_esperado


class ReservaForm(forms.ModelForm):
    cantidad = forms.IntegerField(min_value=1, max_value=3, initial=1)

    class Meta:
        model = Reserva
        # El nombre y el correo se toman de la cuenta, por eso solo se piden RUT y cantidad
        fields = ['rut', 'cantidad']
        labels = {'rut': 'RUT'}
        widgets = {'rut': forms.TextInput(attrs={'placeholder': '12.345.678-5'})}

    def __init__(self, *args, comic=None, **kwargs):
        # Guardamos el cómic para poder revisar su stock
        super().__init__(*args, **kwargs)
        self.comic = comic

    def clean_cantidad(self):
        cantidad = self.cleaned_data['cantidad']
        if self.comic and cantidad > self.comic.stock:
            raise forms.ValidationError(
                f'No hay stock suficiente. Ejemplares disponibles: {self.comic.stock}'
            )
        return cantidad

    def clean_rut(self):
        rut = self.cleaned_data['rut']
        if not rut_es_valido(rut):
            raise forms.ValidationError('El RUT no es válido. Ejemplo: 12.345.678-5')
        return rut


class RegistroForm(UserCreationForm):
    first_name = forms.CharField(label='Nombre', max_length=150)
    email = forms.EmailField(label='Correo')

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username', 'first_name', 'email']

    def clean_email(self):
        correo = self.cleaned_data['email'].lower()
        # El correo no se puede repetir entre cuentas
        if User.objects.filter(email__iexact=correo).exists():
            raise forms.ValidationError('Ya existe una cuenta con este correo.')
        return correo