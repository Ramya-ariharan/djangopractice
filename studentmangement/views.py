from django.shortcuts import render,HttpResponse

# Create your views here.
def greetstudent(request):
    return HttpResponse('hello student')