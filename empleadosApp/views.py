from django.shortcuts import render
from empleadosApp.models import Empleado
from empleadosApp.forms import EmpleadoRegistroForm

from django.urls import reverse
from django.http import HttpResponseRedirect


# Create your views here.

def empleadoData(request):
    empleados = Empleado.objects.all() #Select * from empleados;
    data = {'empleados' : empleados}
    return render(request, 'empleadosApp/empleados.html', data)

def crearEmpleados(request):
    form = EmpleadoRegistroForm()

    if request.method == "POST":
        form = EmpleadoRegistroForm(request.POST)
        if form.is_valid():
            print("Formulario valido")
            print("Nombre: ", form.cleaned_data['nombre'])
            print("Email: ", form.cleaned_data['email'])
            print("Telefono: ", form.cleaned_data['telefono'])
            form.save()
            form = EmpleadoRegistroForm()
            return HttpResponseRedirect(reverse('empleadoData'))

    data = {'form' : form}
    return render(request, 'empleadosApp/registroEmpleado.html',data)