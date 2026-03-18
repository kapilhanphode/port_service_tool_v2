from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Service
from .serializers import ServiceSerializer


class ServiceViewSet(ModelViewSet):

    serializer_class = ServiceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Service.objects.filter(is_active=True)

    def destroy(self, request, *args, **kwargs):
        """
        Optional: If you want soft delete instead of hard delete
        """
        service = self.get_object()
        service.is_active = False
        service.save()

        return Response({
            "message": "Service deactivated successfully"
        })