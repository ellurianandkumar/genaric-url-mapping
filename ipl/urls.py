"""
URL configuration for ipl project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from SRH.views import *
from RCB.views import *
from PBKS.views import *
from MI.views import *
from GT.views import *
from LSG.views import *
from KKR.views import *
from CSK.views import *
from RR.views import *
from DC.views import *




urlpatterns = [
    path('admin/', admin.site.urls),
    path('srhcaptain/',srhcaptain,name='srhcaptain'),
    path('srhvicecaptain/',srhvicecaptain,name='srhvicecaptain'),
    path('rcbcaptain/',rcbcaptain,name='rcbcaptain'),
    path('rcbvicecaptain/',rcbvicecaptain,name='rcbvicecaptain'),
    path('cskcaptain/',cskcaptain,name='cskcaptain'),
    path('cskvicecaptain/',cskvicecaptain,name='cskvicecaptain'),
    path('micaptain/',micaptain,name='micaptain'),
    path('mivicecaptain/',mivicecaptain,name='mivicecaptain'),
    path('dccaptain/',dccaptain,name='dccaptain'),
    path('dcvicecaptain/',dcvicecaptain,name='dcvicecaptain'),

    
]
