from rest_framework.permissions import AllowAny
from rest_framework import generics
from .serializers import RegisterSerializer

class RegisterView(generics.CreateAPIView):
    """
    API endpoint that allows new users to register.
    """
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]
