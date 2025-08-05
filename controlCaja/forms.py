

from django import forms
from controlCaja.models import Caja


class RegistroForm(forms.ModelForm):
    class Meta:
        model = Caja
        fields = ['created_at','monto', 'tipo', 'metodo_pago', 'description']
        widgets = {
            'monto': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Monto', 'required': True}),
            'tipo': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'metodo_pago': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'description': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Descripción'}),
            'created_at': forms.DateInput(attrs={'type': 'date', 'class': 'form-control', 'required': True}),
        }