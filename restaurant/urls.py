from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import BookingViewSet, MenuItemViewSet, RegisterView, home

router = DefaultRouter()
router.register(r'menu', MenuItemViewSet, basename='menu')
router.register(r'bookings', BookingViewSet, basename='bookings')

urlpatterns = [
    path('', home, name='home'),
    path('api/', include(router.urls)),
    path('api/register/', RegisterView.as_view(), name='register'),
]
