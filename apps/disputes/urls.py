from rest_framework.routers import DefaultRouter
from .views import DisputeViewSet

router = DefaultRouter()
router.register('', DisputeViewSet, basename='disputes')
urlpatterns = router.urls