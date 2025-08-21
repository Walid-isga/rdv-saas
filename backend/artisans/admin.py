
from django.contrib import admin
from .models import Artisan, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "slug")

@admin.register(Artisan)
class ArtisanAdmin(admin.ModelAdmin):
    list_display = ("id", "display_name", "ville", "whatsapp_number", "is_active", "created_at")
    search_fields = ("display_name", "ville", "whatsapp_number")
    list_filter = ("ville", "is_active")
    filter_horizontal = ("metiers",)


