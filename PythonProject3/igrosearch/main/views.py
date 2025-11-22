from django.shortcuts import render


def index(request):
    return render(request, 'main/index.html')
def gay1(request):
    return render(request, 'main/GAY1.html')
def gay2(request):
    return render(request, 'main/GAY2.html')

# Create your views here.
