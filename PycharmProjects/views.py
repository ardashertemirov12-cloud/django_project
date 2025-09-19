from django.shortcuts import render
from django.http import HttpResponse

def  salom_beruvchi(request):
    return HttpResponse("Assalomu aleykum Ardasher Aka")

def alik_ol(request):
    return HttpResponse("Valeykum Asalom")

def shahar(request):
    return HttpResponse("Termez shahar")

def viloyat(request):
    return HttpResponse("Termez shahar, Surxandaryo viloyati")

def mamlakat(request):
    return HttpResponse("Termez shahar, Surxandaryo viloyati, O'zbekiston Respublikasi")

def shahar_viloyat(request):
    return HttpResponse("Termiz shahar, Surxandaryo viloyati")

def shahar_viloyat_mamlakat(request):
    return HttpResponse("Termiz shahar, Surxandaryo viloyati, O'zbekiston Respublikasi.")




