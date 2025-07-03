from rest_framework import viewsets, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Booking
from .serializers import BookingSerializer


class BookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cancel_booking(request, pk):
    try:
        booking = Booking.objects.get(pk=pk)
    except Booking.DoesNotExist:
        return Response({'detail': 'No such reservation!'}, status=status.HTTP_404_NOT_FOUND)
    
    if booking.user != request.user:
        return Response({'detail': 'شما اجازه لغو این رزرو را ندارید.'}, status=status.HTTP_403_FORBIDDEN)
    
    booking.delete()
    return Response({'detail': 'رزرو با موفقیت لغو شد.'}, status=status.HTTP_204_NO_CONTENT)
