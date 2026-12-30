from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request, 'finance/home.html')
def features(request):
    return render(request, 'finance/features.html')