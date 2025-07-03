from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookingViewSet, cancel_booking
router = DefaultRouter()
router.register('r', BookingViewSet, basename='booking')

urlpatterns = [
    path('', include(router.urls)),
    path('<int:pk>/cancel/', cancel_booking, name="cancel-booking")
]
