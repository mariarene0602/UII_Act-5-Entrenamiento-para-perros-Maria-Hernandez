from django.shortcuts import render

from .models import Entrenador

# Create your views here.
def index(request):
    entrenadores = Entrenador.objects.all()
    return render(request, 'index.html', {'entrenadores': entrenadores})