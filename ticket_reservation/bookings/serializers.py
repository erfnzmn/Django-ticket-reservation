from rest_framework import serializers
from .models import Booking 


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'
        read_only_fields = ['user', 'booked_at']

        def validate(self, data):
            transport = data['transport']
            seat_number = data['seat_number']

            if Booking.objects.filter(transport = transport, seat_number=seat_number).exists():
                raise serializers.ValidationError("This seat has already been reserved!")
            
            return data