from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def micaptain(request):
    return HttpResponse('Captain of mi  ---> Surya Kumar Yadav')

def mivicecaptain(request):
    return HttpResponse( 'Vice Captain of mi  ---> Tilak Varma' )
