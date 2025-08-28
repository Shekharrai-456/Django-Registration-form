from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
# Create your views here.

def home(request):
    context= {}
    return render(request, 'myapp/home.html',context)

def contacts(request):
    context= {}
    return render(request, 'myapp/contacts.html',context)

def liscence_policy(request):
    context= {}
    return render(request, 'myapp/liscence_polic.html',context)

def data_security(request):
    context= {}
    return render(request, 'myapp/data_security.html',context)

def user_agreement(request):
    context= {}
    return render(request, 'myapp/user_agreement.html',context)


@login_required
def dashboard(request):
    context= {}
    return render(request, 'myapp/dashboard.html',context)


