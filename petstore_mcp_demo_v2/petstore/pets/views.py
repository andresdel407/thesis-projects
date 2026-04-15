from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Category, Pet
from .serializers import CategorySerializer, PetSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class PetViewSet(viewsets.ModelViewSet):
    queryset = Pet.objects.select_related("category").all()
    serializer_class = PetSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["name", "status"]

    @action(detail=False, methods=["get"], url_path="by-status")
    def by_status(self, request):
        status = request.query_params.get("status", "available")
        pets = self.get_queryset().filter(status=status)
        serializer = self.get_serializer(pets, many=True)
        return Response(serializer.data)
