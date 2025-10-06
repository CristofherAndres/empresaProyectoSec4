from django.contrib import admin
from empleadosApp.models import Empleado

# Register your models here.

class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ['id','nombre','email','telefono']

admin.site.register(Empleado, EmpleadoAdmin)

