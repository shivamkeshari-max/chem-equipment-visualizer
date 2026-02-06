"""
URL configuration for equipment app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EquipmentViewSet, DatasetViewSet

router = DefaultRouter()
router.register(r'equipment', EquipmentViewSet)
router.register(r'datasets', DatasetViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
