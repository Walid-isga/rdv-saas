from django.contrib import admin
from .models import Reservation

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("id", "artisan", "client_name", "client_phone", "date", "start_time", "status", "created_at")
    list_filter = ("artisan", "status", "date")
    search_fields = ("client_name", "client_phone", "artisan__display_name")

