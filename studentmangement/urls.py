from django.urls import path,include
from studentmangement.views import greetstudent

urlpatterns = [
    
    path('greet/',greetstudent,name='greetstudent')
]

