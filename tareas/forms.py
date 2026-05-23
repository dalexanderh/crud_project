from django import forms
from .models import Tarea


class TareaForm(forms.ModelForm):

    class Meta:
        model = Tarea
        fields = ['titulo', 'descripcion', 'completada']

        widgets = {
            'titulo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ingrese título'
                }
            ),

            'descripcion': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Ingrese descripción'
                }
            ),

            'completada': forms.CheckboxInput(
                attrs={
                    'class': 'form-check-input'
                }
            ),
        }