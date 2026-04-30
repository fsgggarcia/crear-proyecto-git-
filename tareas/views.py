from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponse
from .models import Tarea

def hello(request):
    return render(request, "home.html")

def tareas(request):
    tasks = Tarea.objects.all()
    return render(request, "tareas.html", {
        "tareas": tasks
    })

def creartarea(request):
    if request.method == "GET":
        return render(request, "creartarea.html")
    
    else:
        nombre = request.POST.get("nombre")
        descripcion = request.POST.get("descripcion")
        fecha = request.POST.get("fecha")
        tarea = Tarea(
            nombre=nombre, 
            descripcion=descripcion, 
            fecha=fecha
        )
        tarea.save()

        return redirect("tareas")


def editartarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, pk=tarea_id)
    if request.method == "GET":
        return render(request, "editartarea.html", {
        "tarea": tarea
    })
    
    else:
        tarea.nombre= request.POST.get("nombre")
        tarea.descripcion = request.POST.get("descripcion")
        tarea.fecha = request.POST.get("fecha")
        tarea.save()
        return redirect("tareas")
    

    
def eliminartarea(request, tarea_id):
    tarea = get_object_or_404(Tarea, pk=tarea_id)
    if request.method == "POST":
        tarea.delete()
        return redirect("tareas")