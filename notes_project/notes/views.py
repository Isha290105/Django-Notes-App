from rest_framework import viewsets
from .models import Note
from .serializers import NoteSerializer
from django.shortcuts import render

class NoteViewSet(viewsets.ModelViewSet):
    queryset = Note.objects.all()
    serializer_class = NoteSerializer

def index(request):
    return render(request, 'notes/index.html')