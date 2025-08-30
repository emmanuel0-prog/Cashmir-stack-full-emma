from django.contrib import admin
from .models import Menace, Dossier, Note, Piece, Annotation, Circuit, NoteTimer
admin.site.register([Menace, Dossier, Note, Piece, Annotation, Circuit, NoteTimer])
