from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.notes.api import NoteViewSet, DossierViewSet, MenaceViewSet, UploadView, StatsView
from apps.accounts.api import AuthView, MeView

router = DefaultRouter()
router.register(r'notes', NoteViewSet, basename='notes')
router.register(r'dossiers', DossierViewSet, basename='dossiers')
router.register(r'menaces', MenaceViewSet, basename='menaces')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/login/', AuthView.as_view()),
    path('api/me/', MeView.as_view()),
    path('api/', include(router.urls)),
    path('api/upload/', UploadView.as_view()),
    path('api/dashboard/', StatsView.as_view()),
]
