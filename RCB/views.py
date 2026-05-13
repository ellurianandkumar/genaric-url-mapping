from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def rcbcaptain(request):
    return HttpResponse('Captain of RCb  ---> Rajat Patidar')

def rcbvicecaptain(request):
    return HttpResponse('Vice Captain of RCb  ---> Jitesh Sharma')
