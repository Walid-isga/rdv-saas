
from django.contrib import admin
from .models import Slot

@admin.register(Slot)
class SlotAdmin(admin.ModelAdmin):
    list_display = ("id", "artisan", "weekday", "start_time", "end_time", "is_closed")
    list_filter = ("artisan", "weekday", "is_closed")
    search_fields = ("artisan__display_name",)


