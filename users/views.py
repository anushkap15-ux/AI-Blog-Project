from django import http
from django.shortcuts import render

# Create your views here.
def sign_up(request):
    return render(request, 'users/sign_up.html')

def login(request):
    return render(request, 'users/login.html')

def profile(request):
    return render(request, 'users/profile.html')

def logout(request):
    return http.HttpResponseRedirect('/login/')