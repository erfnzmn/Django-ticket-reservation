from django.urls import path, include
from rest_framework.routers import DefaultRouter, SimpleRouter
from .views import BookingViewSet, cancel_booking

router = SimpleRouter()
router.register(r'', BookingViewSet, basename='booking')
urlpatterns = [
    path('', include(router.urls)),
    path('<int:pk>/cancel/', cancel_booking, name="cancel-booking")
]
