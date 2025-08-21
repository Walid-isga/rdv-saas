
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Slot
from .serializers import SlotSerializer, BulkSlotSerializer

class SlotListView(generics.ListCreateAPIView):
    serializer_class = SlotSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        artisan = self.request.user.artisan
        return Slot.objects.filter(artisan=artisan)

    def perform_create(self, serializer):
        serializer.save(artisan=self.request.user.artisan)

    def create(self, request, *args, **kwargs):
        if isinstance(request.data, list):
            serializer = BulkSlotSerializer(data=request.data, context={'request': request})
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            headers = self.get_success_headers(serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
        return super().create(request, *args, **kwargs)

class SlotDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Slot.objects.all()
    serializer_class = SlotSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        artisan = self.request.user.artisan
        return Slot.objects.filter(artisan=artisan)


