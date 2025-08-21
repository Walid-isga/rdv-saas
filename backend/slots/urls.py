
from django.urls import path
from .views import SlotListView, SlotDetailView

urlpatterns = [
    path("", SlotListView.as_view(), name="slot_list"),
    path("<int:pk>/", SlotDetailView.as_view(), name="slot_detail"),
]


