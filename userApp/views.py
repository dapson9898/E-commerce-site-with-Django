from django.shortcuts import render

# Create your views here.

def home(request):
    states = ["Abuja", "Kogi", "Lagos"]
    return render(request, template_name = "index.html", context={"name": "Olayinka", "states" : states})