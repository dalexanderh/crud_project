from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Tarea
from .forms import TareaForm


# LISTAR TAREAS
def lista_tareas(request):
    tareas = Tarea.objects.all()
    return render(request, 'tareas/lista.html', {'tareas': tareas})


# CREAR TAREA
def crear_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, '¡Tarea creada exitosamente!')
            return redirect('lista_tareas')

    else:
        form = TareaForm()

    return render(
        request,
        'tareas/formulario.html',
        {
            'form': form,
            'accion': 'Crear'
        }
    )


# EDITAR TAREA
def editar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)

    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)

        if form.is_valid():
            form.save()
            messages.success(request, '¡Tarea actualizada exitosamente!')
            return redirect('lista_tareas')

    else:
        form = TareaForm(instance=tarea)

    return render(
        request,
        'tareas/formulario.html',
        {
            'form': form,
            'accion': 'Editar'
        }
    )


# ELIMINAR TAREA
def eliminar_tarea(request, id):
    tarea = get_object_or_404(Tarea, id=id)

    if request.method == 'POST':
        tarea.delete()
        messages.success(request, '¡Tarea eliminada exitosamente!')
        return redirect('lista_tareas')

    return render(
        request,
        'tareas/confirmar_eliminar.html',
        {
            'tarea': tarea
        }
    )