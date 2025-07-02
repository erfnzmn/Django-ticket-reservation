from django.shortcuts import render
from rest_framework import viewsets
from .models import Transport
from .serializers import transportSerializer
from rest_framework.permissions import AllowAny
# Create your views here.

class TransportViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Transport.objects.all()
    serializer_class = transportSerializer
    permission_classes = [AllowAny]
