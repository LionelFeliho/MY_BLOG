from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import APIEntryViewSet, ArticleViewSet, HealthCheckView, ProjectViewSet

router = DefaultRouter()
router.register("articles", ArticleViewSet, basename="article")
router.register("projects", ProjectViewSet, basename="project")
router.register("api-catalog", APIEntryViewSet, basename="api-entry")

urlpatterns = [
    path("health/", HealthCheckView.as_view(), name="health-check"),
    path("", include(router.urls)),
]
