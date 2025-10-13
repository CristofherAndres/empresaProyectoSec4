from django import forms
from empleadosApp.models import Empleado
from django.core import validators

#Editar
class EmpleadoRegistroForm(forms.Form):
    nombre = forms.CharField(validators=[
        validators.MinLengthValidator(5),
        validators.MaxLengthValidator(20),
    ])
    email = forms.CharField()
    telefono = forms.CharField(required=False)

    def clean_email(self):
        inputEmail = self.cleaned_data['email']
        if inputEmail.find('@') == -1:
            raise forms.ValidationError("El correo deberia contener un @")
        return inputEmail

#Insertar
class EmpleadoRegistroForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = '__all__'

    nombre = forms.CharField(validators=[
        validators.MinLengthValidator(5),
        validators.MaxLengthValidator(20),
    ])
    email = forms.CharField()
    telefono = forms.CharField(required=False)

    def clean_email(self):
        inputEmail = self.cleaned_data['email']
        if inputEmail.find('@') == -1:
            raise forms.ValidationError("El correo deberia contener un @")
        return inputEmail
    
    """ Se le envian las clases de bs5 """
    nombre.widget.attrs['class'] = 'form-control'
    email.widget.attrs['class'] = 'form-control'
    telefono.widget.attrs['class'] = 'form-control'