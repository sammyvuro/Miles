from django.shortcuts import render, redirect
from django.views import View
from webapp.models import Cake, Contact, AboutUs
from .forms import RegisterationForm

# Create your views here.

class Registration(View):
    def get(self, request):
        userForm = RegisterationForm()
        return render(request, 'registration.html', {'userForm':userForm})
    
    def post(self, request):
        userForm = RegisterationForm()
        if userForm.is_valid():
            userForm.save()
        else:
            return redirect('registration.html')
        
        return render(request, 'AdminInterface.html', {'userForm': userForm})


class UpdateCake(View):
    def get(self, request):
        cake = Cake.objects.get(all)
        return render(request, 'cakeInterface.html', {'cake':cake})
    
    def post(self, request, pk):
        cake = Cake.objects.get(isinstance=pk)
        if cake.is_valid():
            cake.instance = cake
