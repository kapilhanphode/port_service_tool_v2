from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Q
from core.permissions.role_permissions import IsClientOrAdmin
from core.throttles import LoginUserThrottle
from .models import PurchaseOrder
from .serializers import PurchaseOrderSerializer


class PurchaseOrderViewSet(ModelViewSet):

    serializer_class = PurchaseOrderSerializer
    permission_classes = [IsAuthenticated, IsClientOrAdmin]
    throttle_classes = [LoginUserThrottle]

    def get_queryset(self):

        user = self.request.user

        queryset = PurchaseOrder.objects.filter(is_deleted=False)

        # 🔐 Data Isolation
        if user.user_type == "client":
            queryset = queryset.filter(client_company__created_by=user)

        elif user.user_type == "supplier":
            queryset = queryset.filter(supplier_company__created_by=user)

        # 📌 Status Filter
        status_param = self.request.GET.get("status")
        if status_param:
            queryset = queryset.filter(status=status_param)

        # 🔍 Search Filter
        search_param = self.request.GET.get("search")
        if search_param:
            queryset = queryset.filter(
                Q(client_company__name__icontains=search_param) |
                Q(supplier_company__name__icontains=search_param)
            )

        return queryset

    def destroy(self, request, *args, **kwargs):

        order = self.get_object()
        order.is_deleted = True
        order.save()

        return Response({
            "message": "Purchase order deleted successfully"
        })