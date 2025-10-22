from django.shortcuts import render

# Create your views here.
from .models import Mochila

def lista_mochilas(request):
    mochilas = Mochila.objects.all()
    return render(request, 'core/lista_mochilas.html', {'mochilas': mochilas})
def inicio(request):
    return render(request, 'core/inicio.html')