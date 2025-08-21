
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterArtisanView, ArtisanDetailView, ArtisanListView

urlpatterns = [
    path("register/", RegisterArtisanView.as_view(), name="register"),
    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("me/", ArtisanDetailView.as_view(), name="artisan_me"),
    path("", ArtisanListView.as_view(), name="artisan_list"),
    path("<int:pk>/", ArtisanDetailView.as_view(), name="artisan_detail"),
]


