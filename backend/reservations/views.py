
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Reservation
from .serializers import ReservationSerializer, PublicReservationSerializer
from artisans.models import Artisan
from django.utils import timezone
import requests
import os

class ReservationListView(generics.ListAPIView):
    serializer_class = ReservationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        artisan = self.request.user.artisan
        return Reservation.objects.filter(artisan=artisan)

class ReservationDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        artisan = self.request.user.artisan
        return Reservation.objects.filter(artisan=artisan)

class PublicReservationCreateView(generics.CreateAPIView):
    queryset = Reservation.objects.all()
    serializer_class = PublicReservationSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        artisan_id = self.request.data.get("artisan")
        date = self.request.data.get("date")
        start_time = self.request.data.get("start_time")

        # Validate that the requested slot is available (simplified for now)
        # In a real app, this would check against the Slot model for the artisan
        # and ensure no overlapping reservations.
        # For now, just check if date and time are in the future.
        reservation_datetime = timezone.datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
        if reservation_datetime < timezone.now():
            raise serializers.ValidationError({"detail": "La date et l'heure de la réservation doivent être dans le futur."}) # type: ignore

        artisan = Artisan.objects.get(id=artisan_id)
        reservation = serializer.save(artisan=artisan, status="pending")

        # Simulate sending WhatsApp message
        whatsapp_api_base = os.environ.get("WHATSAPP_API_BASE")
        whatsapp_api_token = os.environ.get("WHATSAPP_API_TOKEN")

        if whatsapp_api_base and whatsapp_api_token:
            message = f"Nouvelle réservation pour {reservation.client_name} le {reservation.date} à {reservation.start_time}."
            payload = {
                "token": whatsapp_api_token,
                "to": artisan.whatsapp_number,
                "body": message
            }
            try:
                requests.post(f"{whatsapp_api_base}/messages/chat", json=payload)
            except requests.exceptions.RequestException as e:
                print(f"Error sending WhatsApp message: {e}")

        # Simulate Google Calendar event creation (placeholder)
        if os.environ.get("GOOGLE_CALENDAR_ENABLED", "false").lower() == "true":
            print("Google Calendar integration is enabled, but not implemented yet.")

        return reservation


