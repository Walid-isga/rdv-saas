
from rest_framework import serializers
from .models import Slot

class SlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = Slot
        fields = ["id", "artisan", "weekday", "start_time", "end_time", "is_closed"]
        read_only_fields = ["artisan"]

class BulkSlotSerializer(serializers.Serializer):
    slots = SlotSerializer(many=True)

    def create(self, validated_data):
        slots_data = validated_data.get("slots")
        artisan = self.context["request"].user.artisan
        slots = []
        for slot_data in slots_data:
            slot_data["artisan"] = artisan.id
            slot = Slot.objects.create(artisan=artisan, **slot_data)
            slots.append(slot)
        return slots


