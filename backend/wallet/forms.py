from django import forms
from .models import Usuario, Transaccion


class UsuarioForm(forms.ModelForm):
    """
    Formulario para crear y editar usuarios.
    """
    class Meta:
        model = Usuario
        fields = ['nombre', 'email', 'saldo']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ingrese el nombre'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'ejemplo@correo.com'
            }),
            'saldo': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0'
            }),
        }


class TransaccionForm(forms.ModelForm):
    """
    Formulario para crear transacciones.
    """
    class Meta:
        model = Transaccion
        fields = ['usuario', 'monto', 'tipo', 'descripcion']
        widgets = {
            'usuario': forms.Select(attrs={
                'class': 'form-control'
            }),
            'monto': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0.01'
            }),
            'tipo': forms.Select(attrs={
                'class': 'form-control'
            }),
            'descripcion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción opcional'
            }),
        }

    def clean_monto(self):
        monto = self.cleaned_data.get('monto')
        if monto <= 0:
            raise forms.ValidationError("El monto debe ser mayor a cero.")
        return monto

    def clean(self):
        cleaned_data = super().clean()
        usuario = cleaned_data.get('usuario')
        tipo = cleaned_data.get('tipo')
        monto = cleaned_data.get('monto')

        if usuario and tipo == 'egreso' and monto:
            if monto > usuario.saldo:
                raise forms.ValidationError(
                    f"Saldo insuficiente. El usuario tiene ${usuario.saldo} disponible."
                )
        
        return cleaned_data
