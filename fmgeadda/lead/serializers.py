from rest_framework import serializers
from .models import Lead

class LeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lead
        fields = ['id', 'full_name', 'email', 'phone_number','city','state','college', 'course','visit_count','created_at','updated_at']
        extra_kwargs = {
            "college": {"required": False, "allow_null": True},
        }
