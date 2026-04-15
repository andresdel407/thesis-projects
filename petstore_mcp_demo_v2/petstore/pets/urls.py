from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, PetViewSet

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="category")
router.register("pets", PetViewSet, basename="pet")

urlpatterns = [
    path("", include(router.urls)),
]
