from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Q
from core.permissions.role_permissions import IsClientOrAdmin
from core.throttles import LoginUserThrottle
from .models import Quotation
from .serializers import QuotationSerializer


class QuotationViewSet(ModelViewSet):

    serializer_class = QuotationSerializer
    permission_classes = [IsAuthenticated, IsClientOrAdmin]
    # throttle_classes = [LoginUserThrottle]

    def get_queryset(self):

        user = self.request.user

        queryset = Quotation.objects.filter(is_deleted=False)

        # 🔐 Data Isolation
        if user.user_type == "supplier":
            queryset = queryset.filter(submitted_by=user)

        elif user.user_type == "client":
            queryset = queryset.filter(rfq__created_by=user)

        # 📌 Status Filter
        status_param = self.request.GET.get("status")
        if status_param:
            queryset = queryset.filter(status=status_param)

        # 🔍 Search Filter
        search_param = self.request.GET.get("search")
        if search_param:
            queryset = queryset.filter(
                Q(rfq__title__icontains=search_param) |
                Q(notes__icontains=search_param)
            )

        return queryset

    def perform_create(self, serializer):
        serializer.save(submitted_by=self.request.user)

    def destroy(self, request, *args, **kwargs):

        quotation = self.get_object()
        quotation.is_deleted = True
        quotation.save()

        return Response({
            "message": "Quotation deleted successfully"
        })