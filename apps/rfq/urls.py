from rest_framework.routers import DefaultRouter
from .views import RFQViewSet

router = DefaultRouter()
router.register("", RFQViewSet, basename="rfqs")

urlpatterns = router.urls