from django import forms
from .models import RegistroActividad

class RegistroActividadForm(forms.ModelForm):
    class Meta:
        model = RegistroActividad
        fields = ['empleado', 'tipo', 'fecha', 'horas_trabajadas']