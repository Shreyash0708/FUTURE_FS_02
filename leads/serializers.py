from rest_framework import serializers
from .models import Lead, Note

class NoteSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source='author.username', read_only=True)

    class Meta:
        model = Note
        fields = ['id', 'content', 'created_at', 'author_username']

class LeadSerializer(serializers.ModelSerializer):
    notes = NoteSerializer(many=True, read_only=True)

    class Meta:
        model = Lead
        fields = ['id', 'name', 'email', 'source', 'status', 'created_at', 'updated_at', 'notes']

class LeadCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lead
        fields = ['name', 'email', 'source', 'status']
