from django.shortcuts import render

# Create your views here.
def painel_vigilante(request):
    return render(request, 'vigilante/index.html')