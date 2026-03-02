from __future__ import annotations

from django.conf import settings
from django.db import models
from django.utils import timezone


class PublishStatus(models.TextChoices):
    DRAFT = "draft", "Draft"
    PUBLISHED = "published", "Published"


class APIStatus(models.TextChoices):
    ACTIVE = "active", "Active"
    INACTIVE = "inactive", "Inactive"


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Article(TimeStampedModel):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    hero_image = models.ImageField(upload_to="articles/heroes/", blank=True, null=True)
    excerpt = models.CharField(max_length=400)
    body = models.TextField()
    tags = models.JSONField(default=list, blank=True)
    category = models.CharField(max_length=120)
    youtube_links = models.JSONField(default=list, blank=True)
    status = models.CharField(max_length=16, choices=PublishStatus.choices, default=PublishStatus.DRAFT)
    published_at = models.DateTimeField(blank=True, null=True)
    seo_title = models.CharField(max_length=255, blank=True)
    seo_description = models.CharField(max_length=320, blank=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="articles",
    )

    class Meta:
        ordering = ["-published_at", "-created_at"]

    def __str__(self) -> str:
        return self.title

    def save(self, *args, **kwargs) -> None:  # type: ignore[override]
        if self.status == PublishStatus.PUBLISHED and self.published_at is None:
            self.published_at = timezone.now()
        if self.status == PublishStatus.DRAFT:
            self.published_at = None
        super().save(*args, **kwargs)


class Project(TimeStampedModel):
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    short_desc = models.CharField(max_length=400)
    long_desc = models.TextField()
    tech_stack = models.JSONField(default=list, blank=True)
    links = models.JSONField(default=dict, blank=True)
    status = models.CharField(max_length=16, choices=PublishStatus.choices, default=PublishStatus.DRAFT)
    featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["-featured", "-updated_at"]

    def __str__(self) -> str:
        return self.name


class ProjectImage(TimeStampedModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="projects/images/")
    alt_text = models.CharField(max_length=255, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "id"]

    def __str__(self) -> str:
        return f"{self.project.name} image #{self.id}"


class APIEntry(TimeStampedModel):
    name = models.CharField(max_length=255)
    subdomain_url = models.CharField(max_length=255, unique=True)
    description = models.TextField()
    docs_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    status = models.CharField(max_length=16, choices=APIStatus.choices, default=APIStatus.ACTIVE)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "API entries"

    def __str__(self) -> str:
        return self.name
