
from rest_framework import serializers
from .models import Reservation

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = ["id", "artisan", "client_name", "client_phone", "date", "start_time", "status", "notes", "created_at"]
        read_only_fields = ["artisan", "created_at"]

class PublicReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = ["artisan", "client_name", "client_phone", "date", "start_time", "notes"]



