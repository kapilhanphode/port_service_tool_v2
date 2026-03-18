from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Q
from core.permissions.role_permissions import IsClientOrAdmin, IsClientSupplierOrAdmin
from core.throttles import LoginUserThrottle
from core.tasks import send_rfq_notification
from .models import RFQ
from .serializers import RFQSerializer


class RFQViewSet(ModelViewSet):

    serializer_class = RFQSerializer
    permission_classes = [IsAuthenticated, IsClientOrAdmin]
    throttle_classes = [LoginUserThrottle]

    def get_permissions(self):
        """
        Assign permissions based on the action:
        - 'create', 'update', 'partial_update', 'destroy' → client or admin
        - 'list', 'retrieve' → client, supplier, or admin
        """
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAuthenticated, IsClientOrAdmin]
        else:  # list & retrieve
            permission_classes = [IsAuthenticated, IsClientSupplierOrAdmin]
        return [perm() for perm in permission_classes]

    def get_queryset(self):

        user = self.request.user

        queryset = RFQ.objects.filter(is_deleted=False)

        # 🔐 Data Isolation
        if user.user_type == "client":
            queryset = queryset.filter(created_by=user)

        elif user.user_type == "supplier":
            # Suppliers see all RFQs (marketplace behavior)
            queryset = queryset.all()

        # 📌 Status Filter
        status_param = self.request.GET.get("status")
        if status_param:
            queryset = queryset.filter(status=status_param)

        # 🔍 Search Filter
        search_param = self.request.GET.get("search")
        if search_param:
            queryset = queryset.filter(title__icontains=search_param)

        return queryset

    def perform_create(self, serializer):

        rfq = serializer.save(created_by=self.request.user)

        # 🔥 Async Task (Celery)
        send_rfq_notification.delay(rfq.id)

    def destroy(self, request, *args, **kwargs):

        rfq = self.get_object()
        rfq.is_deleted = True
        rfq.save()

        return Response({
            "message": "RFQ deleted successfully"
        })