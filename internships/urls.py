from rest_framework.routers import DefaultRouter
from .views import InternshipRequestViewSet


router = DefaultRouter()
router.register(
    r'internships',
    InternshipRequestViewSet,
    basename='internship'
)

urlpatterns = router.urls