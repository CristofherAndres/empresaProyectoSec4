from django.shortcuts import render
from empleadosApp.models import Empleado
from empleadosApp.forms import EmpleadoRegistroForm


# Create your views here.

def empleadoData(request):
    empleados = Empleado.objects.all() #Select * from empleados;
    data = {'empleados' : empleados}
    return render(request, 'empleadosApp/empleados.html', data)

def crearEmpleados(request):
    form = EmpleadoRegistroForm
    data = {'form' : form}
    return render(request, 'empleadosApp/registroEmpleado.html',data)