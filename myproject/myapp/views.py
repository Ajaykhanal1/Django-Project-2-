from django.shortcuts import render

# Create your views here.
def home(request):
    context ={
        "username":"Ajay khanal",
        "age":22,
        "email":"khanalajay9848@gmail.com",
        'fruits': ['Apple','Banana','Mango','Cherry']
    }
    return render(request, 'home.html', context )

def about(request):
    return render(request, 'about.html')
