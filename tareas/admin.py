from django.contrib import admin

# Register your models here.
from .models import Tarea
@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
 list_display = ('id', 'titulo', 'completada', 'fecha_creacion')
 list_filter = ('completada',)
 search_fields = ('titulo', 'descripcion')