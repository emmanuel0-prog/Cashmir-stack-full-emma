from django.db import models
from django.contrib.auth.models import User

class Menace(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): return self.name

class Dossier(models.Model):
    menace = models.ForeignKey(Menace, on_delete=models.CASCADE, related_name='dossiers')
    title = models.CharField(max_length=200)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    closed = models.BooleanField(default=False)

    def __str__(self): return self.title

NOTE_STATES = [
    ('draft','Brouillon'),
    ('submitted','Soumise'),
    ('accepted','Accepté'),
    ('returned','Renvoyé'),
    ('nobase','Sans Base'),
    ('rejected','Rejeté'),
    ('suspended','Suspendu'),
    ('validated','Validée'),
    ('closed','Clôturée')
]

class Note(models.Model):
    dossier = models.ForeignKey(Dossier, on_delete=models.CASCADE, related_name='notes')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    concerne = models.CharField(max_length=300)
    faits = models.TextField()
    observations = models.TextField()
    evaluation = models.TextField()
    suggestions = models.TextField()
    version = models.PositiveIntegerField(default=1)
    state = models.CharField(max_length=20, choices=NOTE_STATES, default='draft')
    unread_for = models.ManyToManyField(User, blank=True, related_name='unread_notes')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Piece(models.Model):
    note = models.ForeignKey(Note, on_delete=models.CASCADE, related_name='pieces')
    file = models.FileField(upload_to='pieces/')
    title = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Annotation(models.Model):
    note = models.ForeignKey(Note, on_delete=models.CASCADE, related_name='annotations')
    by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

class Circuit(models.Model):
    name = models.CharField(max_length=100)
    steps = models.JSONField(default=list)  # ex: ['Conseiller','Coordination','Cabinet','Boss']
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

class NoteTimer(models.Model):
    note = models.OneToOneField(Note, on_delete=models.CASCADE, related_name='timer')
    deadline = models.DateTimeField()  # 48h/96h selon step
    step = models.CharField(max_length=50)  # Conseiller / Coordination / Cabinet
    escalated = models.BooleanField(default=False)
