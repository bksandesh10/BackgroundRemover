from rest_framework import serializers
from .models import Photo

class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Photo
        fields = ['id', 'original', 'output', 'upload_date']
