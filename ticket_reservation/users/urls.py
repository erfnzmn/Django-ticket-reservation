from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView

urlpatterns = [
    # ثبت‌نام
    path('register/', RegisterView.as_view(), name='register'),
    # دریافت توکن
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # تازه‌سازی توکن
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
