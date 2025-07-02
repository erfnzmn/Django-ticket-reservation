from rest_framework import viewsets, filters
from .models import Transport
from .serializers import TransportSerializer
from rest_framework.permissions import AllowAny
from django_filters.rest_framework import DjangoFilterBackend

class TransportViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer
    permission_classes = [AllowAny]

    filter_backends = [DjangoFilterBackend, filters.OrderingFilter, filters.SearchFilter]
    filterset_fields = ['origin', 'destination']   # فیلتر بر مبنای این فیلدها
    ordering_fields = ['price', 'departure_time']  # مرتب‌سازی مجاز
    search_fields = ['origin', 'destination']      # جستجو با ?search=
