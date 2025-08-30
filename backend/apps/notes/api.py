from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from django.utils import timezone
from django.db import transaction
from .models import Menace, Dossier, Note, Piece, Annotation, Circuit, NoteTimer
from .serializers import MenaceSerializer, DossierSerializer, NoteSerializer, CircuitSerializer

class MenaceViewSet(viewsets.ModelViewSet):
    queryset = Menace.objects.all().order_by('-created_at')
    serializer_class = MenaceSerializer
    permission_classes = [permissions.IsAuthenticated]

class DossierViewSet(viewsets.ModelViewSet):
    queryset = Dossier.objects.all().order_by('-created_at')
    serializer_class = DossierSerializer
    permission_classes = [permissions.IsAuthenticated]

class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all().order_by('-updated_at')
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def create(self, request, *args, **kwargs):
        # handle versioning and state
        return super().create(request, *args, **kwargs)

class UploadView(APIView):
    parser_classes = (MultiPartParser, FormParser)
    permission_classes = [permissions.IsAuthenticated]
    def post(self, request):
        note_id = request.data.get('note')
        file = request.data.get('file')
        if not (note_id and file):
            return Response({'detail':'note and file required'}, status=400)
        note = Note.objects.get(id=note_id)
        piece = Piece.objects.create(note=note, file=file, title=file.name)
        return Response({'id': piece.id, 'title': piece.title})

class StatsView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response({
            'to_read': Note.objects.filter(unread_for=request.user).count(),
            'drafts': Note.objects.filter(author=request.user, state='draft').count(),
            'submitted': Note.objects.filter(author=request.user, state='submitted').count(),
        })
