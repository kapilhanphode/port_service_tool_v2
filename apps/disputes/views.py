from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from core.permissions.role_permissions import IsAdmin
from .models import Dispute
from .serializers import DisputeSerializer


class DisputeViewSet(ModelViewSet):

    serializer_class = DisputeSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def get_queryset(self):

        user = self.request.user
        if user.user_type == "admin":
            return Dispute.objects.all()
        return Dispute.objects.filter(raised_by=user)

    def perform_create(self, serializer):
        serializer.save(raised_by=self.request.user)