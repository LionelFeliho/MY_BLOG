from __future__ import annotations

import re

from django.db import connection
from django.db.models import QuerySet
from django.shortcuts import get_object_or_404
from drf_spectacular.utils import (
    OpenApiExample,
    OpenApiParameter,
    OpenApiResponse,
    extend_schema,
    extend_schema_view,
    inline_serializer,
)
from rest_framework import serializers, status, viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .filters import APIEntryFilter, ArticleFilter, ProjectFilter
from .models import APIEntry, Article, Project, PublishStatus
from .permissions import IsAdminOrEditorOrReadOnly
from .schema_examples import (
    API_ENTRY_CREATE_REQUEST_EXAMPLES,
    API_ENTRY_DELETE_ERROR_RESPONSE_EXAMPLES,
    API_ENTRY_DELETE_SUCCESS_RESPONSE_EXAMPLES,
    API_ENTRY_LIST_QUERY_EXAMPLES,
    API_ENTRY_LIST_ERROR_RESPONSE_EXAMPLES,
    API_ENTRY_PERMISSION_ERROR_RESPONSE_EXAMPLES,
    API_ENTRY_LIST_RESPONSE_EXAMPLES,
    API_ENTRY_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
    API_ENTRY_RETRIEVE_RESPONSE_EXAMPLES,
    API_ENTRY_SUCCESS_RESPONSE_EXAMPLES,
    API_ENTRY_UPDATE_REQUEST_EXAMPLES,
    API_ENTRY_VALIDATION_ERROR_RESPONSE_EXAMPLES,
    ARTICLE_CREATE_REQUEST_EXAMPLES,
    ARTICLE_DELETE_ERROR_RESPONSE_EXAMPLES,
    ARTICLE_DELETE_SUCCESS_RESPONSE_EXAMPLES,
    ARTICLE_LIST_QUERY_EXAMPLES,
    ARTICLE_LIST_ERROR_RESPONSE_EXAMPLES,
    ARTICLE_LIST_RESPONSE_EXAMPLES,
    ARTICLE_PERMISSION_ERROR_RESPONSE_EXAMPLES,
    ARTICLE_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
    ARTICLE_RETRIEVE_RESPONSE_EXAMPLES,
    ARTICLE_SUCCESS_RESPONSE_EXAMPLES,
    ARTICLE_UPDATE_REQUEST_EXAMPLES,
    ARTICLE_VALIDATION_ERROR_RESPONSE_EXAMPLES,
    PROJECT_CREATE_REQUEST_EXAMPLES,
    PROJECT_DELETE_ERROR_RESPONSE_EXAMPLES,
    PROJECT_DELETE_SUCCESS_RESPONSE_EXAMPLES,
    PROJECT_LIST_QUERY_EXAMPLES,
    PROJECT_LIST_ERROR_RESPONSE_EXAMPLES,
    PROJECT_LIST_RESPONSE_EXAMPLES,
    PROJECT_PERMISSION_ERROR_RESPONSE_EXAMPLES,
    PROJECT_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
    PROJECT_RETRIEVE_RESPONSE_EXAMPLES,
    PROJECT_SUCCESS_RESPONSE_EXAMPLES,
    PROJECT_UPDATE_REQUEST_EXAMPLES,
    PROJECT_VALIDATION_ERROR_RESPONSE_EXAMPLES,
)
from .serializers import (
    APIEntrySerializer,
    ArticleSerializer,
    DeleteResponseSerializer,
    HealthCheckSerializer,
    ProjectSerializer,
    ValidationErrorSerializer,
)

ARTICLE_LIST_RESPONSE_SERIALIZER = inline_serializer(
    name="ArticleListResponse",
    fields={
        "count": serializers.IntegerField(),
        "next": serializers.URLField(allow_null=True),
        "previous": serializers.URLField(allow_null=True),
        "results": ArticleSerializer(many=True),
    },
)

PROJECT_LIST_RESPONSE_SERIALIZER = inline_serializer(
    name="ProjectListResponse",
    fields={
        "count": serializers.IntegerField(),
        "next": serializers.URLField(allow_null=True),
        "previous": serializers.URLField(allow_null=True),
        "results": ProjectSerializer(many=True),
    },
)

API_ENTRY_LIST_RESPONSE_SERIALIZER = inline_serializer(
    name="APIEntryListResponse",
    fields={
        "count": serializers.IntegerField(),
        "next": serializers.URLField(allow_null=True),
        "previous": serializers.URLField(allow_null=True),
        "results": APIEntrySerializer(many=True),
    },
)

SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _user_can_manage(user) -> bool:  # type: ignore[no-untyped-def]
    if not user or not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    group_names = {group.name.lower() for group in user.groups.all()}
    return user.is_staff and bool({"admin", "editor"} & group_names)


def _validate_slug_or_raise(slug: str) -> None:
    if not SLUG_PATTERN.match(slug):
        raise ValidationError({"slug": ["Slug must contain lowercase letters, numbers, and hyphens only."]})


def _validate_pk_or_raise(pk_value: str) -> int:
    if not pk_value.isdigit() or int(pk_value) <= 0:
        raise ValidationError({"id": ["ID must be a positive integer."]})
    return int(pk_value)


@extend_schema_view(
    list=extend_schema(
        summary="List articles",
        description="Public users get published articles. Admin/editor users can also list drafts.",
        parameters=[
            OpenApiParameter(name="category", type=str, location=OpenApiParameter.QUERY, required=False),
            OpenApiParameter(name="tags", type=str, location=OpenApiParameter.QUERY, required=False),
            OpenApiParameter(name="status", type=str, location=OpenApiParameter.QUERY, required=False),
            OpenApiParameter(name="search", type=str, location=OpenApiParameter.QUERY, required=False),
            OpenApiParameter(name="ordering", type=str, location=OpenApiParameter.QUERY, required=False),
        ],
        examples=ARTICLE_LIST_QUERY_EXAMPLES,
        responses={
            200: OpenApiResponse(
                response=ARTICLE_LIST_RESPONSE_SERIALIZER,
                description="Paginated article list",
                examples=ARTICLE_LIST_RESPONSE_EXAMPLES,
            ),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Invalid filter input",
                examples=ARTICLE_LIST_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    retrieve=extend_schema(
        summary="Retrieve article by slug",
        description="Returns one article. Public users can only access published articles.",
        examples=[
            OpenApiExample(
                "Retrieve SIMM Article",
                parameter_only=("slug", "path"),
                value="simm-delta-daily-margin",
            ),
            OpenApiExample(
                "Retrieve CVA Article",
                parameter_only=("slug", "path"),
                value="cva-backtesting-notes",
            ),
        ],
        responses={
            200: OpenApiResponse(response=ArticleSerializer, examples=ARTICLE_RETRIEVE_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Invalid slug",
                examples=ARTICLE_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
            ),
            404: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Article not found",
                examples=ARTICLE_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    create=extend_schema(
        summary="Create article",
        description="Create an article as admin/editor.",
        request=ArticleSerializer,
        examples=ARTICLE_CREATE_REQUEST_EXAMPLES,
        responses={
            201: OpenApiResponse(response=ArticleSerializer, examples=ARTICLE_SUCCESS_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Validation errors",
                examples=ARTICLE_VALIDATION_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Permission errors",
                examples=ARTICLE_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    update=extend_schema(
        summary="Update article",
        description="Replace an article payload by slug.",
        request=ArticleSerializer,
        examples=ARTICLE_UPDATE_REQUEST_EXAMPLES,
        responses={
            200: OpenApiResponse(response=ArticleSerializer, examples=ARTICLE_SUCCESS_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Validation errors",
                examples=ARTICLE_VALIDATION_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Permission errors",
                examples=ARTICLE_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    partial_update=extend_schema(
        summary="Partially update article",
        request=ArticleSerializer,
        examples=ARTICLE_UPDATE_REQUEST_EXAMPLES,
        responses={
            200: OpenApiResponse(response=ArticleSerializer, examples=ARTICLE_SUCCESS_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Validation errors",
                examples=ARTICLE_VALIDATION_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Permission errors",
                examples=ARTICLE_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    destroy=extend_schema(
        summary="Delete article",
        examples=[
            OpenApiExample(
                "Delete SIMM Article",
                parameter_only=("slug", "path"),
                value="simm-delta-daily-margin",
            ),
            OpenApiExample(
                "Delete CVA Article",
                parameter_only=("slug", "path"),
                value="cva-backtesting-notes",
            ),
        ],
        responses={
            200: OpenApiResponse(
                response=DeleteResponseSerializer,
                description="Article deleted",
                examples=ARTICLE_DELETE_SUCCESS_RESPONSE_EXAMPLES,
            ),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Invalid slug",
                examples=ARTICLE_DELETE_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Insufficient permissions",
                examples=ARTICLE_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
            404: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Article not found",
                examples=ARTICLE_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
)
class ArticleViewSet(viewsets.ModelViewSet):
    serializer_class = ArticleSerializer
    permission_classes = [IsAdminOrEditorOrReadOnly]
    filterset_class = ArticleFilter
    search_fields = ("title", "excerpt", "body", "category", "tags")
    ordering_fields = ("published_at", "created_at", "updated_at", "title")
    lookup_field = "slug"

    def get_queryset(self) -> QuerySet[Article]:
        queryset = Article.objects.select_related("author").all()
        if _user_can_manage(self.request.user):
            return queryset
        return queryset.filter(status=PublishStatus.PUBLISHED)

    def get_object(self):
        queryset = self.get_queryset()
        slug = self.kwargs["slug"]
        _validate_slug_or_raise(slug)
        obj = get_object_or_404(queryset, slug=slug)
        self.check_object_permissions(self.request, obj)
        return obj

    def perform_create(self, serializer: ArticleSerializer) -> None:
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(author=user)

    def destroy(self, request, *args, **kwargs):  # type: ignore[no-untyped-def]
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({"detail": "Deleted successfully."}, status=status.HTTP_200_OK)


@extend_schema_view(
    list=extend_schema(
        summary="List projects",
        description="Public users get published projects. Admin/editor users can also list drafts.",
        parameters=[
            OpenApiParameter(name="status", type=str, location=OpenApiParameter.QUERY, required=False),
            OpenApiParameter(name="featured", type=bool, location=OpenApiParameter.QUERY, required=False),
            OpenApiParameter(name="tech", type=str, location=OpenApiParameter.QUERY, required=False),
            OpenApiParameter(name="ordering", type=str, location=OpenApiParameter.QUERY, required=False),
        ],
        examples=PROJECT_LIST_QUERY_EXAMPLES,
        responses={
            200: OpenApiResponse(
                response=PROJECT_LIST_RESPONSE_SERIALIZER,
                description="Paginated project list",
                examples=PROJECT_LIST_RESPONSE_EXAMPLES,
            ),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Invalid filter input",
                examples=PROJECT_LIST_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    retrieve=extend_schema(
        summary="Retrieve project by slug",
        examples=[
            OpenApiExample(
                "Retrieve SIMM Project",
                parameter_only=("slug", "path"),
                value="isda-simm-margin-engine",
            ),
            OpenApiExample(
                "Retrieve RWA Project",
                parameter_only=("slug", "path"),
                value="rwa-analytics-portal",
            ),
        ],
        responses={
            200: OpenApiResponse(response=ProjectSerializer, examples=PROJECT_RETRIEVE_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Invalid slug",
                examples=PROJECT_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
            ),
            404: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Project not found",
                examples=PROJECT_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    create=extend_schema(
        summary="Create project",
        request=ProjectSerializer,
        examples=PROJECT_CREATE_REQUEST_EXAMPLES,
        responses={
            201: OpenApiResponse(response=ProjectSerializer, examples=PROJECT_SUCCESS_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Validation errors",
                examples=PROJECT_VALIDATION_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Permission errors",
                examples=PROJECT_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    update=extend_schema(
        summary="Update project",
        request=ProjectSerializer,
        examples=PROJECT_UPDATE_REQUEST_EXAMPLES,
        responses={
            200: OpenApiResponse(response=ProjectSerializer, examples=PROJECT_SUCCESS_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Validation errors",
                examples=PROJECT_VALIDATION_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Permission errors",
                examples=PROJECT_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    partial_update=extend_schema(
        summary="Partially update project",
        request=ProjectSerializer,
        examples=PROJECT_UPDATE_REQUEST_EXAMPLES,
        responses={
            200: OpenApiResponse(response=ProjectSerializer, examples=PROJECT_SUCCESS_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Validation errors",
                examples=PROJECT_VALIDATION_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Permission errors",
                examples=PROJECT_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    destroy=extend_schema(
        summary="Delete project",
        examples=[
            OpenApiExample(
                "Delete SIMM Project",
                parameter_only=("slug", "path"),
                value="isda-simm-margin-engine",
            ),
            OpenApiExample(
                "Delete RWA Project",
                parameter_only=("slug", "path"),
                value="rwa-analytics-portal",
            ),
        ],
        responses={
            200: OpenApiResponse(
                response=DeleteResponseSerializer,
                description="Project deleted",
                examples=PROJECT_DELETE_SUCCESS_RESPONSE_EXAMPLES,
            ),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Invalid slug",
                examples=PROJECT_DELETE_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Insufficient permissions",
                examples=PROJECT_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
            404: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Project not found",
                examples=PROJECT_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
)
class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAdminOrEditorOrReadOnly]
    filterset_class = ProjectFilter
    search_fields = ("name", "short_desc", "long_desc", "tech_stack")
    ordering_fields = ("featured", "updated_at", "created_at", "name")
    lookup_field = "slug"

    def get_queryset(self) -> QuerySet[Project]:
        queryset = Project.objects.prefetch_related("images").all()
        if _user_can_manage(self.request.user):
            return queryset
        return queryset.filter(status=PublishStatus.PUBLISHED)

    def get_object(self):
        queryset = self.get_queryset()
        slug = self.kwargs["slug"]
        _validate_slug_or_raise(slug)
        obj = get_object_or_404(queryset, slug=slug)
        self.check_object_permissions(self.request, obj)
        return obj

    def destroy(self, request, *args, **kwargs):  # type: ignore[no-untyped-def]
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({"detail": "Deleted successfully."}, status=status.HTTP_200_OK)


@extend_schema_view(
    list=extend_schema(
        summary="List API catalog entries",
        parameters=[
            OpenApiParameter(name="status", type=str, location=OpenApiParameter.QUERY, required=False),
        ],
        examples=API_ENTRY_LIST_QUERY_EXAMPLES,
        responses={
            200: OpenApiResponse(
                response=API_ENTRY_LIST_RESPONSE_SERIALIZER,
                description="Paginated API catalog list",
                examples=API_ENTRY_LIST_RESPONSE_EXAMPLES,
            ),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Invalid filter input",
                examples=API_ENTRY_LIST_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    retrieve=extend_schema(
        summary="Retrieve API catalog entry",
        examples=[
            OpenApiExample(
                "Retrieve First API",
                parameter_only=("id", "path"),
                value=1,
            ),
            OpenApiExample(
                "Retrieve Second API",
                parameter_only=("id", "path"),
                value=2,
            ),
        ],
        responses={
            200: OpenApiResponse(response=APIEntrySerializer, examples=API_ENTRY_RETRIEVE_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Invalid API entry id",
                examples=API_ENTRY_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
            ),
            404: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="API entry not found",
                examples=API_ENTRY_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    create=extend_schema(
        summary="Create API catalog entry",
        request=APIEntrySerializer,
        examples=API_ENTRY_CREATE_REQUEST_EXAMPLES,
        responses={
            201: OpenApiResponse(response=APIEntrySerializer, examples=API_ENTRY_SUCCESS_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Validation errors",
                examples=API_ENTRY_VALIDATION_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Permission errors",
                examples=API_ENTRY_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    update=extend_schema(
        summary="Update API catalog entry",
        request=APIEntrySerializer,
        examples=API_ENTRY_UPDATE_REQUEST_EXAMPLES,
        responses={
            200: OpenApiResponse(response=APIEntrySerializer, examples=API_ENTRY_SUCCESS_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Validation errors",
                examples=API_ENTRY_VALIDATION_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Permission errors",
                examples=API_ENTRY_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    partial_update=extend_schema(
        summary="Partially update API catalog entry",
        request=APIEntrySerializer,
        examples=API_ENTRY_UPDATE_REQUEST_EXAMPLES,
        responses={
            200: OpenApiResponse(response=APIEntrySerializer, examples=API_ENTRY_SUCCESS_RESPONSE_EXAMPLES),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Validation errors",
                examples=API_ENTRY_VALIDATION_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Permission errors",
                examples=API_ENTRY_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
    destroy=extend_schema(
        summary="Delete API catalog entry",
        examples=[
            OpenApiExample(
                "Delete API 1",
                parameter_only=("id", "path"),
                value=1,
            ),
            OpenApiExample(
                "Delete API 2",
                parameter_only=("id", "path"),
                value=2,
            ),
        ],
        responses={
            200: OpenApiResponse(
                response=DeleteResponseSerializer,
                description="API entry deleted",
                examples=API_ENTRY_DELETE_SUCCESS_RESPONSE_EXAMPLES,
            ),
            400: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Invalid API entry id",
                examples=API_ENTRY_DELETE_ERROR_RESPONSE_EXAMPLES,
            ),
            403: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="Insufficient permissions",
                examples=API_ENTRY_PERMISSION_ERROR_RESPONSE_EXAMPLES,
            ),
            404: OpenApiResponse(
                response=ValidationErrorSerializer,
                description="API entry not found",
                examples=API_ENTRY_RETRIEVE_ERROR_RESPONSE_EXAMPLES,
            ),
        },
    ),
)
class APIEntryViewSet(viewsets.ModelViewSet):
    serializer_class = APIEntrySerializer
    permission_classes = [IsAdminOrEditorOrReadOnly]
    filterset_class = APIEntryFilter
    search_fields = ("name", "subdomain_url", "description")
    ordering_fields = ("name", "updated_at")
    lookup_field = "id"

    def get_queryset(self) -> QuerySet[APIEntry]:
        queryset = APIEntry.objects.all()
        if _user_can_manage(self.request.user):
            return queryset
        return queryset.filter(status="active")

    def get_object(self):
        queryset = self.get_queryset()
        pk = _validate_pk_or_raise(str(self.kwargs["id"]))
        obj = get_object_or_404(queryset, id=pk)
        self.check_object_permissions(self.request, obj)
        return obj

    def destroy(self, request, *args, **kwargs):  # type: ignore[no-untyped-def]
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({"detail": "Deleted successfully."}, status=status.HTTP_200_OK)


@extend_schema(
    summary="Health check",
    description="Returns API and database readiness for load balancers and uptime checks.",
    responses={
        200: OpenApiResponse(
            response=HealthCheckSerializer,
            description="Service healthy",
            examples=[
                OpenApiExample(
                    "Healthy",
                    value={"status": "ok", "database": "ok", "service": "lionel-feliho-backend"},
                    response_only=True,
                ),
                OpenApiExample(
                    "Healthy (Warm)",
                    value={"status": "ok", "database": "ok", "service": "lionel-feliho-backend"},
                    response_only=True,
                ),
            ],
        ),
        503: OpenApiResponse(
            response=HealthCheckSerializer,
            description="Service degraded",
            examples=[
                OpenApiExample(
                    "Database Unavailable",
                    value={"status": "degraded", "database": "error", "service": "lionel-feliho-backend"},
                    response_only=True,
                ),
                OpenApiExample(
                    "Startup Failure",
                    value={"status": "degraded", "database": "error", "service": "lionel-feliho-backend"},
                    response_only=True,
                ),
            ],
        ),
    },
)
class HealthCheckView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request):  # type: ignore[no-untyped-def]
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
            return Response(
                {"status": "ok", "database": "ok", "service": "lionel-feliho-backend"},
                status=status.HTTP_200_OK,
            )
        except Exception:
            return Response(
                {"status": "degraded", "database": "error", "service": "lionel-feliho-backend"},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
