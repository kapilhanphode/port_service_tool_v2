from rest_framework.routers import DefaultRouter
from .views import CommissionViewSet

router = DefaultRouter()
router.register('', CommissionViewSet, basename='commissions')

urlpatterns = router.urls