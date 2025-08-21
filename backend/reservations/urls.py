
from django.urls import path
from .views import ReservationListView, ReservationDetailView, PublicReservationCreateView

urlpatterns = [
    path("", ReservationListView.as_view(), name="reservation_list"),
    path("<int:pk>/", ReservationDetailView.as_view(), name="reservation_detail"),
    path("public/", PublicReservationCreateView.as_view(), name="public_reservation_create"),
]


