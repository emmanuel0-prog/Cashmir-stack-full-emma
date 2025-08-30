from celery import shared_task
from django.utils import timezone
from .models import NoteTimer

@shared_task
def escalate_notes():
    now = timezone.now()
    for t in NoteTimer.objects.filter(escalated=False, deadline__lt=now):
        # TODO: change state / reassign per business rules
        t.escalated = True
        t.save()
