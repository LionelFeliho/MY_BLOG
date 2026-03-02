from __future__ import annotations

from typing import Any

from rest_framework import serializers

from .models import APIEntry, Article, Project, ProjectImage, PublishStatus

ALLOWED_LINK_KEYS = {"github", "demo", "docs"}


class ProjectImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProjectImage
        fields = ("id", "image_url", "alt_text", "sort_order", "created_at")
        read_only_fields = fields

    def get_image_url(self, obj: ProjectImage) -> str:
        request = self.context.get("request")
        if not obj.image:
            return ""
        if request:
            return request.build_absolute_uri(obj.image.url)
        return obj.image.url


class ArticleSerializer(serializers.ModelSerializer):
    hero_image_url = serializers.SerializerMethodField()
    tags = serializers.ListField(
        child=serializers.CharField(max_length=50),
        allow_empty=True,
        required=False,
    )
    youtube_links = serializers.ListField(
        child=serializers.URLField(max_length=500),
        allow_empty=True,
        required=False,
    )

    class Meta:
        model = Article
        fields = (
            "id",
            "title",
            "slug",
            "hero_image",
            "hero_image_url",
            "excerpt",
            "body",
            "tags",
            "category",
            "youtube_links",
            "status",
            "published_at",
            "seo_title",
            "seo_description",
            "author",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("published_at", "created_at", "updated_at")

    def get_hero_image_url(self, obj: Article) -> str:
        request = self.context.get("request")
        if not obj.hero_image:
            return ""
        if request:
            return request.build_absolute_uri(obj.hero_image.url)
        return obj.hero_image.url

    def validate_tags(self, value: list[str]) -> list[str]:
        normalized = [tag.strip().lower() for tag in value if tag.strip()]
        deduped = list(dict.fromkeys(normalized))
        return deduped

    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        status = attrs.get("status", getattr(self.instance, "status", PublishStatus.DRAFT))
        body = attrs.get("body", getattr(self.instance, "body", ""))
        excerpt = attrs.get("excerpt", getattr(self.instance, "excerpt", ""))

        if status == PublishStatus.PUBLISHED and (not body.strip() or not excerpt.strip()):
            raise serializers.ValidationError(
                {"status": "Published articles require both excerpt and body content."}
            )
        return attrs


class ProjectSerializer(serializers.ModelSerializer):
    images = ProjectImageSerializer(many=True, read_only=True)
    tech_stack = serializers.ListField(
        child=serializers.CharField(max_length=80),
        allow_empty=True,
        required=False,
    )

    class Meta:
        model = Project
        fields = (
            "id",
            "name",
            "slug",
            "short_desc",
            "long_desc",
            "tech_stack",
            "links",
            "status",
            "featured",
            "images",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("created_at", "updated_at")

    def validate_links(self, value: dict[str, str]) -> dict[str, str]:
        if not isinstance(value, dict):
            raise serializers.ValidationError("links must be a JSON object.")

        invalid_keys = set(value.keys()) - ALLOWED_LINK_KEYS
        if invalid_keys:
            raise serializers.ValidationError(
                f"Unsupported link keys: {', '.join(sorted(invalid_keys))}. "
                f"Allowed keys: {', '.join(sorted(ALLOWED_LINK_KEYS))}."
            )
        return value


class APIEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = APIEntry
        fields = (
            "id",
            "name",
            "subdomain_url",
            "description",
            "docs_url",
            "github_url",
            "status",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("created_at", "updated_at")


class ValidationErrorSerializer(serializers.Serializer):
    detail = serializers.CharField(required=False)
    status = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        help_text="Field-level validation messages.",
    )
    slug = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        help_text="Field-level validation messages.",
    )
    id = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        help_text="Field-level validation messages.",
    )
    tags = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        help_text="Field-level validation messages.",
    )
    featured = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        help_text="Field-level validation messages.",
    )
    links = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        help_text="Field-level validation messages.",
    )
    subdomain_url = serializers.ListField(
        child=serializers.CharField(),
        required=False,
        help_text="Field-level validation messages.",
    )


class DeleteResponseSerializer(serializers.Serializer):
    detail = serializers.CharField()


class HealthCheckSerializer(serializers.Serializer):
    status = serializers.CharField()
    database = serializers.CharField()
    service = serializers.CharField()
