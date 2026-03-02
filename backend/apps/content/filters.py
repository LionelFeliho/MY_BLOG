from __future__ import annotations

import django_filters

from .models import APIEntry, Article, Project


class ArticleFilter(django_filters.FilterSet):
    tags = django_filters.CharFilter(method="filter_tags")
    category = django_filters.CharFilter(field_name="category", lookup_expr="iexact")
    status = django_filters.CharFilter(field_name="status", lookup_expr="exact")

    class Meta:
        model = Article
        fields = ("category", "status", "tags")

    def filter_tags(self, queryset, name, value):  # type: ignore[no-untyped-def]
        tags = [tag.strip().lower() for tag in value.split(",") if tag.strip()]
        for tag in tags:
            queryset = queryset.filter(tags__contains=[tag])
        return queryset


class ProjectFilter(django_filters.FilterSet):
    status = django_filters.CharFilter(field_name="status", lookup_expr="exact")
    featured = django_filters.BooleanFilter(field_name="featured")
    tech = django_filters.CharFilter(method="filter_tech")

    class Meta:
        model = Project
        fields = ("status", "featured", "tech")

    def filter_tech(self, queryset, name, value):  # type: ignore[no-untyped-def]
        techs = [tech.strip() for tech in value.split(",") if tech.strip()]
        for tech in techs:
            queryset = queryset.filter(tech_stack__contains=[tech])
        return queryset


class APIEntryFilter(django_filters.FilterSet):
    status = django_filters.CharFilter(field_name="status", lookup_expr="exact")

    class Meta:
        model = APIEntry
        fields = ("status",)
