from rest_framework import serializers
from apps.models import ContactPage

class ContactPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactPage
        fields = '__all__'
        read_only_fields = ["id", "created_at"]