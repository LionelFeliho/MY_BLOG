from django.contrib import admin

from .models import APIEntry, Article, Project, ProjectImage


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "category", "published_at", "updated_at")
    list_filter = ("status", "category", "created_at", "updated_at")
    search_fields = ("title", "excerpt", "body", "slug")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("created_at", "updated_at")
    filter_horizontal: tuple[str, ...] = ()
    fieldsets = (
        ("Core", {"fields": ("title", "slug", "status", "author")}),
        ("Content", {"fields": ("hero_image", "excerpt", "body")}),
        ("Metadata", {"fields": ("category", "tags", "youtube_links", "published_at")}),
        ("SEO", {"fields": ("seo_title", "seo_description")}),
        ("Audit", {"fields": ("created_at", "updated_at")}),
    )


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    fields = ("image", "alt_text", "sort_order")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "featured", "updated_at")
    list_filter = ("status", "featured", "updated_at")
    search_fields = ("name", "short_desc", "long_desc", "slug")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")
    inlines = [ProjectImageInline]
    fieldsets = (
        ("Core", {"fields": ("name", "slug", "status", "featured")}),
        ("Description", {"fields": ("short_desc", "long_desc")}),
        ("Tech and Links", {"fields": ("tech_stack", "links")}),
        ("Audit", {"fields": ("created_at", "updated_at")}),
    )


@admin.register(APIEntry)
class APIEntryAdmin(admin.ModelAdmin):
    list_display = ("name", "subdomain_url", "status", "updated_at")
    list_filter = ("status",)
    search_fields = ("name", "subdomain_url", "description")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Core", {"fields": ("name", "subdomain_url", "status")}),
        ("Details", {"fields": ("description", "docs_url", "github_url")}),
        ("Audit", {"fields": ("created_at", "updated_at")}),
    )
