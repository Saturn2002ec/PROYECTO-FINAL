from django.shortcuts import render, redirect
from .models import Empleado, RegistroActividad
from .forms import RegistroActividadForm

def lista_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'recursos_humanos/lista_empleados.html', {'empleados': empleados})

def registrar_actividad(request):
    if request.method == 'POST':
        form = RegistroActividadForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('rrhh_lista_empleados')
    else:
        form = RegistroActividadForm()
    return render(request, 'recursos_humanos/registrar_actividad.html', {'form': form}) 