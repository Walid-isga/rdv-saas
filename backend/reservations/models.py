
from django.db import models
from artisans.models import Artisan

class Reservation(models.Model):
    STATUS_CHOICES = [
        ("pending", "En attente"),
        ("confirmed", "Confirmée"),
        ("canceled", "Annulée"),
    ]

    artisan = models.ForeignKey(Artisan, on_delete=models.CASCADE, related_name="reservations")
    client_name = models.CharField(max_length=255)
    client_phone = models.CharField(max_length=20)
    date = models.DateField()
    start_time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Réservation pour {self.client_name} avec {self.artisan.display_name} le {self.date} à {self.start_time}"


