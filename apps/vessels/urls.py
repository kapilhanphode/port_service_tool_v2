from rest_framework.routers import DefaultRouter
from .views import VesselViewSet

router = DefaultRouter()
router.register("", VesselViewSet, basename="vessels")

urlpatterns = router.urls
