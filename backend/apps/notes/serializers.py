from rest_framework import serializers
from .models import Menace, Dossier, Note, Piece, Annotation, Circuit

class PieceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Piece
        fields = ['id','title','file','created_at']

class AnnotationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Annotation
        fields = ['id','text','created_at','by']

class NoteSerializer(serializers.ModelSerializer):
    pieces = PieceSerializer(many=True, read_only=True)
    annotations = AnnotationSerializer(many=True, read_only=True)
    class Meta:
        model = Note
        fields = '__all__'

class DossierSerializer(serializers.ModelSerializer):
    notes = NoteSerializer(many=True, read_only=True)
    class Meta:
        model = Dossier
        fields = '__all__'

class MenaceSerializer(serializers.ModelSerializer):
    dossiers = DossierSerializer(many=True, read_only=True)
    class Meta:
        model = Menace
        fields = '__all__'

class CircuitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Circuit
        fields = '__all__'
