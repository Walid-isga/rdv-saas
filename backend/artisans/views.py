
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Artisan, Category
from .serializers import RegisterArtisanSerializer, ArtisanSerializer, CategorySerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

class RegisterArtisanView(generics.CreateAPIView):
    queryset = Artisan.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterArtisanSerializer

class ArtisanListView(generics.ListAPIView):
    queryset = Artisan.objects.filter(is_active=True)
    serializer_class = ArtisanSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["ville", "metiers__slug"]
    search_fields = ["display_name", "bio"]
    ordering_fields = ["rating_avg", "created_at"]

class ArtisanDetailView(generics.RetrieveUpdateAPIView):
    queryset = Artisan.objects.all()
    serializer_class = ArtisanSerializer
    lookup_field = "pk"

    def get_object(self):
        # Allow artisan to retrieve/update their own profile using /api/auth/me/
        if self.kwargs.get("pk") == "me" or not self.kwargs.get("pk"):
            if not self.request.user.is_authenticated:
                from rest_framework.exceptions import NotAuthenticated
                raise NotAuthenticated("Vous devez être connecté")
            try:
                return Artisan.objects.get(user=self.request.user)
            except Artisan.DoesNotExist:
                from rest_framework.exceptions import NotFound
                raise NotFound("Profil artisan non trouvé")
        return super().get_object()

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = (permissions.AllowAny,)


