from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def cskcaptain(request):
    return HttpResponse('Captain of CSK  ---> Ruturaj Gaikwad')

def cskvicecaptain(request):
    return HttpResponse('Vice Captain of csk  ---> Sanju Samson')
