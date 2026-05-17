from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hospital Home")

def services(request):
    return HttpResponse("Hospital Services")