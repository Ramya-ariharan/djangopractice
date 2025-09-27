from django.urls import path,include
from patientrecord.views import *

urlpatterns = [
    
 
    path('greet/',greetpatient,name='welcome'),
    path('patients/',Patient_view.as_view(),name='getall'),
    path('patients/delete/<int:id>/',Patient_filterview.as_view(),name='deletebyid'),
    path('patients/get/<int:id>/',Patient_filterview.as_view(),name='getbyid'),
    path('patients/update/<int:id>/',Patient_filterview.as_view(),name='updatebyid'),
    path('patients/patcheditvalue/<int:id>/',Patient_filterview.as_view(),name='updatebyidonlyparticular value')



]
