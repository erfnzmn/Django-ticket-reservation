from django.db import models
from django.contrib.auth.models import User
from transport.models import Transport
# Create your models here.

class bookings(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    transport = models.ForeignKey(Transport, on_delete= models.CASCADE)
    seat_number = models.IntegerField()
    booked_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.user.username} - {self.transport} - seat {self.seat_number}"
