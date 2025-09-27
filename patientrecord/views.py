from django.shortcuts import render,HttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.status import *

from patientrecord.models import *
from patientrecord.serializer import *

# Create your views here.
def greetpatient(request):
    return HttpResponse('welcome to lora hospital')
# getall um delete and edit by id um panamuidiyathy

class Patient_view(APIView):
    # def get(self,request):
   
    #         pat=Patients.objects.all()
    #         serializers=PatientSerializer(pat,many=True)
    #         return Response({'msg':'sucssess','data':serializers.data})

    def get(self, request):
        """List all patients, optionally filter by query params"""
        patients = Patients.objects.all()
        disease = request.GET.get('disease')
        age = request.GET.get('age')
        gender = request.GET.get('gender')

        if disease:
            patients = patients.filter(disease__iexact=disease)
        if age:
            patients = patients.filter(age=age)
        if gender:
            patients = patients.filter(gender__iexact=gender)

        serializer = PatientSerializer(patients, many=True)
        return Response({'msg': 'success', 'data': serializer.data}, status=HTTP_200_OK)
    
    def post(self,request):
        

        serializers=PatientSerializer(data=request.data)

        if serializers.is_valid():
            serializers.save()
            return Response({'msg':'sucssessfuly added','data':serializers.data})

class Patient_filterview(APIView):
     def get(self,request,id=None):
          pat=Patients.objects.get(id=id)
          serializers=PatientSerializer(pat)
          return Response({'msg':'sucssess','data':serializers.data})
     

     def delete(self,request,id=None):
          pat=Patients.objects.get(id=id)
          pat.delete()
          return Response({'msg':'item deleted sucssessfully'})
     
     def put(self,request,id):
          pat=Patients.objects.get(id=id)
          serializers=PatientSerializer(pat,data=request.data)

          if serializers.is_valid():
               serializers.save()
               return Response({'msg':'updated sucssessfully','data':serializers.data})
          
     def patch(self,request,id):
          pat=Patients.objects.get(id=id)

          serializers=PatientSerializer(pat,data=request.data,partial=True)
          
          if serializers.is_valid():
               serializers.save()
               return Response({'msg':'updated successfully'})
          


#works in postmant
#getall http://127.0.0.1:8004/patientrecord/patients/
# http://127.0.0.1:8004/patientrecord/patients/?disease=Fever
        
    