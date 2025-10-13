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
            form.save()
            form = EmpleadoRegistroForm()
            return HttpResponseRedirect(reverse('empleadoData'))

    data = {'form' : form}
    return render(request, 'empleadosApp/registroEmpleado.html',data)

def editarEmpleados(request, id):

    empleado = Empleado.objects.get(id=id)
    form = EmpleadoRegistroForm(instance=empleado)

    if request.method == "POST":
        form = EmpleadoRegistroForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()
            form = EmpleadoRegistroForm()
            return HttpResponseRedirect(reverse('empleadoData'))

    data = {'form' : form}
    return render(request, 'empleadosApp/registroEmpleado.html',data)

def eliminarEmpleado(request, id):
    empleado = Empleado.objects.get(id=id)
    empleado.delete()
    return HttpResponseRedirect(reverse('empleadoData'))
    