from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def srhcaptain(request):
    return HttpResponse('Captain of srh  ---> Pat Cummins')

def srhvicecaptain(request):
    return HttpResponse( 'Vice Captain of srh  ---> Abhishek Sharma' )