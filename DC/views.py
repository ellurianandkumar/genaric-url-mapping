from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def dccaptain(request):
    return HttpResponse('Captain of DC  ---> Axar Patel')

def dcvicecaptain(request):
    return HttpResponse( 'Vice Captain of DC  ---> KL Rahul' )
