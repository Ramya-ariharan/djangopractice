from rest_framework import serializers
from patientrecord.models import *


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patients
        fields = '__all__'