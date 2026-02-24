from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'home.html')
def blueberry(request):
    return render(request, 'blueberry.html')
def mango(request):
    return render(request, 'mango.html')
def contectus(request):
    return render(request, 'contectus.html')
def aboutus(request):
    return render(request, 'aboutus.html')