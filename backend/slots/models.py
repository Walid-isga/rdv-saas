
from django.db import models
from artisans.models import Artisan

class Slot(models.Model):
    artisan = models.ForeignKey(Artisan, on_delete=models.CASCADE, related_name="slots")
    weekday = models.IntegerField(choices=[
        (0, "Lundi"),
        (1, "Mardi"),
        (2, "Mercredi"),
        (3, "Jeudi"),
        (4, "Vendredi"),
        (5, "Samedi"),
        (6, "Dimanche"),
    ])
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_closed = models.BooleanField(default=False)

    class Meta:
        unique_together = ("artisan", "weekday", "start_time", "end_time")
        ordering = ["weekday", "start_time"]

    def __str__(self):
        return f"Créneau pour {self.artisan.display_name} le {self.get_weekday_display()} de {self.start_time} à {self.end_time}"


