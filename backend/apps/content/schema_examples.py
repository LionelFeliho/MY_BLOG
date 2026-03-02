from drf_spectacular.utils import OpenApiExample


ARTICLE_CREATE_REQUEST_EXAMPLES = [
    OpenApiExample(
        "Market Insights Article",
        summary="Publish a production article",
        description="Request body example for publishing an article.",
        value={
            "title": "How SIMM Delta Drives Daily Margin",
            "slug": "simm-delta-daily-margin",
            "excerpt": "A practical XVA desk guide to SIMM delta sensitivities.",
            "body": "In this article we break down the margin impact by bucket...",
            "tags": ["xva", "isda-simm", "risk"],
            "category": "XVA",
            "youtube_links": ["https://www.youtube.com/watch?v=abc123xyz"],
            "status": "published",
            "seo_title": "SIMM Delta and Initial Margin",
            "seo_description": "How SIMM delta sensitivities impact initial margin.",
        },
        request_only=True,
    ),
    OpenApiExample(
        "Draft Article",
        summary="Save as draft for editorial review",
        value={
            "title": "CVA Backtesting Notes",
            "slug": "cva-backtesting-notes",
            "excerpt": "Working notes for CVA backtesting methodology.",
            "body": "Draft body content...",
            "tags": ["cva", "backtesting"],
            "category": "Risk Management",
            "youtube_links": [],
            "status": "draft",
            "seo_title": "CVA Backtesting",
            "seo_description": "Draft post on CVA backtesting.",
        },
        request_only=True,
    ),
]

ARTICLE_UPDATE_REQUEST_EXAMPLES = [
    OpenApiExample(
        "Promote Draft to Published",
        summary="Update status and SEO metadata",
        value={
            "title": "CVA Backtesting Notes (Final)",
            "status": "published",
            "seo_title": "CVA Backtesting for XVA Teams",
            "seo_description": "Finalized CVA backtesting process and controls.",
        },
        request_only=True,
    ),
    OpenApiExample(
        "Update Tags",
        summary="Retag article without changing status",
        value={"tags": ["cva", "xva", "controls"], "category": "XVA"},
        request_only=True,
    ),
]

ARTICLE_LIST_QUERY_EXAMPLES = [
    OpenApiExample(
        "Filter by Category",
        summary="List published articles in XVA category",
        parameter_only=("category", "query"),
        value="XVA",
    ),
    OpenApiExample(
        "Filter by Tags",
        summary="List articles containing both xva and risk tags",
        parameter_only=("tags", "query"),
        value="xva,risk",
    ),
]

ARTICLE_LIST_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Published Articles",
        summary="Standard paginated list response",
        value={
            "count": 2,
            "next": None,
            "previous": None,
            "results": [
                {
                    "id": 12,
                    "title": "How SIMM Delta Drives Daily Margin",
                    "slug": "simm-delta-daily-margin",
                    "hero_image": None,
                    "hero_image_url": "",
                    "excerpt": "A practical XVA desk guide to SIMM delta sensitivities.",
                    "body": "In this article we break down the margin impact by bucket...",
                    "tags": ["xva", "isda-simm", "risk"],
                    "category": "XVA",
                    "youtube_links": ["https://www.youtube.com/watch?v=abc123xyz"],
                    "status": "published",
                    "published_at": "2026-03-01T08:00:00Z",
                    "seo_title": "SIMM Delta and Initial Margin",
                    "seo_description": "How SIMM delta sensitivities impact initial margin.",
                    "author": 1,
                    "created_at": "2026-02-26T09:32:14Z",
                    "updated_at": "2026-03-01T08:00:00Z",
                }
            ],
        },
        response_only=True,
    ),
    OpenApiExample(
        "Filtered Empty Result",
        summary="No records matched the requested filters",
        value={"count": 0, "next": None, "previous": None, "results": []},
        response_only=True,
    ),
]

ARTICLE_LIST_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Invalid Status Filter",
        summary="Unsupported status value",
        value={"status": ["Select a valid choice. archived is not one of the available choices."]},
        response_only=True,
    ),
    OpenApiExample(
        "Invalid Tags Filter",
        summary="Malformed tags query",
        value={"tags": ["Provide comma-separated tag values."]},
        response_only=True,
    ),
]

ARTICLE_RETRIEVE_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Published Article Detail",
        summary="Standard article detail",
        value={
            "id": 12,
            "title": "How SIMM Delta Drives Daily Margin",
            "slug": "simm-delta-daily-margin",
            "hero_image": None,
            "hero_image_url": "",
            "excerpt": "A practical XVA desk guide to SIMM delta sensitivities.",
            "body": "In this article we break down the margin impact by bucket...",
            "tags": ["xva", "isda-simm", "risk"],
            "category": "XVA",
            "youtube_links": ["https://www.youtube.com/watch?v=abc123xyz"],
            "status": "published",
            "published_at": "2026-03-01T08:00:00Z",
            "seo_title": "SIMM Delta and Initial Margin",
            "seo_description": "How SIMM delta sensitivities impact initial margin.",
            "author": 1,
            "created_at": "2026-02-26T09:32:14Z",
            "updated_at": "2026-03-01T08:00:00Z",
        },
        response_only=True,
    ),
    OpenApiExample(
        "Draft Article (Admin View)",
        summary="Draft article visible to admin/editor",
        value={
            "id": 13,
            "title": "CVA Backtesting Notes",
            "slug": "cva-backtesting-notes",
            "hero_image": None,
            "hero_image_url": "",
            "excerpt": "Working notes for CVA backtesting methodology.",
            "body": "Draft body content...",
            "tags": ["cva", "backtesting"],
            "category": "Risk Management",
            "youtube_links": [],
            "status": "draft",
            "published_at": None,
            "seo_title": "CVA Backtesting",
            "seo_description": "Draft post on CVA backtesting.",
            "author": 2,
            "created_at": "2026-03-02T10:30:00Z",
            "updated_at": "2026-03-02T10:30:00Z",
        },
        response_only=True,
    ),
]

ARTICLE_SUCCESS_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Created Article",
        summary="Create success response",
        value={
            "id": 13,
            "title": "CVA Backtesting Notes",
            "slug": "cva-backtesting-notes",
            "hero_image": None,
            "hero_image_url": "",
            "excerpt": "Working notes for CVA backtesting methodology.",
            "body": "Draft body content...",
            "tags": ["cva", "backtesting"],
            "category": "Risk Management",
            "youtube_links": [],
            "status": "draft",
            "published_at": None,
            "seo_title": "CVA Backtesting",
            "seo_description": "Draft post on CVA backtesting.",
            "author": 2,
            "created_at": "2026-03-02T10:30:00Z",
            "updated_at": "2026-03-02T10:30:00Z",
        },
        response_only=True,
    ),
    OpenApiExample(
        "Updated Article",
        summary="Update success response",
        value={
            "id": 13,
            "title": "CVA Backtesting Notes (Final)",
            "slug": "cva-backtesting-notes",
            "status": "published",
            "published_at": "2026-03-02T11:10:00Z",
            "seo_title": "CVA Backtesting for XVA Teams",
            "seo_description": "Finalized CVA backtesting process and controls.",
        },
        response_only=True,
    ),
]

ARTICLE_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Validation Error",
        summary="Invalid payload",
        value={"slug": ["article with this slug already exists."]},
        response_only=True,
    ),
    OpenApiExample(
        "Permission Error",
        summary="Anonymous write attempt",
        value={"detail": "Authentication credentials were not provided."},
        response_only=True,
    ),
]

ARTICLE_VALIDATION_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Duplicate Slug",
        summary="Validation error from unique constraint",
        value={"slug": ["article with this slug already exists."]},
        response_only=True,
    ),
    OpenApiExample(
        "Invalid Publish State",
        summary="Cannot publish empty content",
        value={"status": ["Published articles require both excerpt and body content."]},
        response_only=True,
    ),
]

ARTICLE_PERMISSION_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Auth Required",
        summary="Anonymous write attempt",
        value={"detail": "Authentication credentials were not provided."},
        response_only=True,
    ),
    OpenApiExample(
        "Role Missing",
        summary="Authenticated but missing admin/editor role",
        value={"detail": "You do not have permission to perform this action."},
        response_only=True,
    ),
]

ARTICLE_RETRIEVE_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Invalid Slug Format",
        summary="Slug fails validation",
        value={"slug": ["Slug must contain lowercase letters, numbers, and hyphens only."]},
        response_only=True,
    ),
    OpenApiExample(
        "Not Found",
        summary="Article does not exist",
        value={"detail": "Not found."},
        response_only=True,
    ),
]

ARTICLE_DELETE_SUCCESS_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Delete Success",
        summary="Delete operation confirmation",
        value={"detail": "Deleted successfully."},
        response_only=True,
    ),
    OpenApiExample(
        "Delete Success (Admin)",
        summary="Admin delete confirmation",
        value={"detail": "Deleted successfully."},
        response_only=True,
    ),
]

ARTICLE_DELETE_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Invalid Slug Format",
        summary="Slug fails validation",
        value={"slug": ["Slug must contain lowercase letters, numbers, and hyphens only."]},
        response_only=True,
    ),
    OpenApiExample(
        "Permission Error",
        summary="Write attempted by user without role",
        value={"detail": "You do not have permission to perform this action."},
        response_only=True,
    ),
]


PROJECT_CREATE_REQUEST_EXAMPLES = [
    OpenApiExample(
        "Published Project",
        summary="Create a featured project",
        value={
            "name": "ISDA SIMM Margin Engine",
            "slug": "isda-simm-margin-engine",
            "short_desc": "Microservice to calculate SIMM initial margin in near-real-time.",
            "long_desc": "Project details, architecture and operational model...",
            "tech_stack": ["Python", "FastAPI", "PostgreSQL", "Docker"],
            "links": {
                "github": "https://github.com/lionel-feliho/isda-simm-margin-engine",
                "demo": "https://lionel-feliho-isda-simm.com",
                "docs": "https://lionel-feliho-isda-simm.com/docs",
            },
            "status": "published",
            "featured": True,
        },
        request_only=True,
    ),
    OpenApiExample(
        "Draft Project",
        summary="Create a project as draft",
        value={
            "name": "RWA Analytics Portal",
            "slug": "rwa-analytics-portal",
            "short_desc": "Basel RWA attribution dashboards.",
            "long_desc": "Draft for internal review.",
            "tech_stack": ["Next.js", "Django", "PostgreSQL"],
            "links": {"demo": "https://lionel-feliho-rwa.com"},
            "status": "draft",
            "featured": False,
        },
        request_only=True,
    ),
]

PROJECT_UPDATE_REQUEST_EXAMPLES = [
    OpenApiExample(
        "Mark Project Featured",
        value={"featured": True, "status": "published"},
        request_only=True,
    ),
    OpenApiExample(
        "Update Links",
        value={
            "links": {
                "github": "https://github.com/lionel-feliho/rwa-analytics-portal",
                "docs": "https://lionel-feliho-rwa.com/docs",
            }
        },
        request_only=True,
    ),
]

PROJECT_LIST_QUERY_EXAMPLES = [
    OpenApiExample(
        "Featured Projects",
        parameter_only=("featured", "query"),
        value="true",
    ),
    OpenApiExample(
        "Filter by Tech",
        parameter_only=("tech", "query"),
        value="Python,Django",
    ),
]

PROJECT_LIST_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Projects List",
        value={
            "count": 1,
            "next": None,
            "previous": None,
            "results": [
                {
                    "id": 4,
                    "name": "ISDA SIMM Margin Engine",
                    "slug": "isda-simm-margin-engine",
                    "short_desc": "Microservice to calculate SIMM initial margin in near-real-time.",
                    "long_desc": "Project details, architecture and operational model...",
                    "tech_stack": ["Python", "FastAPI", "PostgreSQL", "Docker"],
                    "links": {
                        "github": "https://github.com/lionel-feliho/isda-simm-margin-engine",
                        "demo": "https://lionel-feliho-isda-simm.com",
                        "docs": "https://lionel-feliho-isda-simm.com/docs",
                    },
                    "status": "published",
                    "featured": True,
                    "images": [],
                    "created_at": "2026-03-01T11:00:00Z",
                    "updated_at": "2026-03-01T11:00:00Z",
                }
            ],
        },
        response_only=True,
    ),
    OpenApiExample(
        "No Published Projects",
        value={"count": 0, "next": None, "previous": None, "results": []},
        response_only=True,
    ),
]

PROJECT_LIST_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Invalid Featured Filter",
        value={"featured": ["Must be a valid boolean value."]},
        response_only=True,
    ),
    OpenApiExample(
        "Invalid Status Filter",
        value={"status": ["Select a valid choice. archived is not one of the available choices."]},
        response_only=True,
    ),
]

PROJECT_RETRIEVE_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Published Project Detail",
        value={
            "id": 4,
            "name": "ISDA SIMM Margin Engine",
            "slug": "isda-simm-margin-engine",
            "short_desc": "Microservice to calculate SIMM initial margin in near-real-time.",
            "long_desc": "Project details, architecture and operational model...",
            "tech_stack": ["Python", "FastAPI", "PostgreSQL", "Docker"],
            "links": {
                "github": "https://github.com/lionel-feliho/isda-simm-margin-engine",
                "demo": "https://lionel-feliho-isda-simm.com",
                "docs": "https://lionel-feliho-isda-simm.com/docs",
            },
            "status": "published",
            "featured": True,
            "images": [],
            "created_at": "2026-03-01T11:00:00Z",
            "updated_at": "2026-03-01T11:00:00Z",
        },
        response_only=True,
    ),
    OpenApiExample(
        "Draft Project (Admin View)",
        value={
            "id": 5,
            "name": "RWA Analytics Portal",
            "slug": "rwa-analytics-portal",
            "short_desc": "Basel RWA attribution dashboards.",
            "long_desc": "Draft for internal review.",
            "tech_stack": ["Next.js", "Django", "PostgreSQL"],
            "links": {"demo": "https://lionel-feliho-rwa.com"},
            "status": "draft",
            "featured": False,
            "images": [],
            "created_at": "2026-03-02T09:00:00Z",
            "updated_at": "2026-03-02T09:00:00Z",
        },
        response_only=True,
    ),
]

PROJECT_SUCCESS_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Created Project",
        value={
            "id": 5,
            "name": "RWA Analytics Portal",
            "slug": "rwa-analytics-portal",
            "status": "draft",
            "featured": False,
        },
        response_only=True,
    ),
    OpenApiExample(
        "Updated Project",
        value={
            "id": 5,
            "name": "RWA Analytics Portal",
            "slug": "rwa-analytics-portal",
            "status": "published",
            "featured": True,
        },
        response_only=True,
    ),
]

PROJECT_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Validation Error",
        value={"links": ["Unsupported link keys: portal. Allowed keys: demo, docs, github."]},
        response_only=True,
    ),
    OpenApiExample(
        "Permission Error",
        value={"detail": "Authentication credentials were not provided."},
        response_only=True,
    ),
]

PROJECT_VALIDATION_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Invalid Links Field",
        value={"links": ["Unsupported link keys: portal. Allowed keys: demo, docs, github."]},
        response_only=True,
    ),
    OpenApiExample(
        "Duplicate Slug",
        value={"slug": ["project with this slug already exists."]},
        response_only=True,
    ),
]

PROJECT_PERMISSION_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Auth Required",
        value={"detail": "Authentication credentials were not provided."},
        response_only=True,
    ),
    OpenApiExample(
        "Role Missing",
        value={"detail": "You do not have permission to perform this action."},
        response_only=True,
    ),
]

PROJECT_RETRIEVE_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Invalid Slug Format",
        value={"slug": ["Slug must contain lowercase letters, numbers, and hyphens only."]},
        response_only=True,
    ),
    OpenApiExample(
        "Not Found",
        value={"detail": "Not found."},
        response_only=True,
    ),
]

PROJECT_DELETE_SUCCESS_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Delete Success",
        value={"detail": "Deleted successfully."},
        response_only=True,
    ),
    OpenApiExample(
        "Delete Success (Admin)",
        value={"detail": "Deleted successfully."},
        response_only=True,
    ),
]

PROJECT_DELETE_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Invalid Slug Format",
        value={"slug": ["Slug must contain lowercase letters, numbers, and hyphens only."]},
        response_only=True,
    ),
    OpenApiExample(
        "Permission Error",
        value={"detail": "You do not have permission to perform this action."},
        response_only=True,
    ),
]


API_ENTRY_CREATE_REQUEST_EXAMPLES = [
    OpenApiExample(
        "Active API Entry",
        value={
            "name": "ISDA SIMM API",
            "subdomain_url": "lionel-feliho-isda-simm.com",
            "description": "Calculation API for SIMM margin and sensitivity aggregation.",
            "docs_url": "https://lionel-feliho-isda-simm.com/docs",
            "github_url": "https://github.com/lionel-feliho/isda-simm-api",
            "status": "active",
        },
        request_only=True,
    ),
    OpenApiExample(
        "Inactive API Entry",
        value={
            "name": "RWA API",
            "subdomain_url": "lionel-feliho-rwa.com",
            "description": "RWA metrics and decomposition API.",
            "docs_url": "https://lionel-feliho-rwa.com/docs",
            "github_url": "https://github.com/lionel-feliho/rwa-api",
            "status": "inactive",
        },
        request_only=True,
    ),
]

API_ENTRY_UPDATE_REQUEST_EXAMPLES = [
    OpenApiExample(
        "Activate API",
        value={"status": "active"},
        request_only=True,
    ),
    OpenApiExample(
        "Update Docs URL",
        value={"docs_url": "https://lionel-feliho-rwa.com/api-docs"},
        request_only=True,
    ),
]

API_ENTRY_LIST_QUERY_EXAMPLES = [
    OpenApiExample(
        "Only Active APIs",
        parameter_only=("status", "query"),
        value="active",
    ),
    OpenApiExample(
        "Only Inactive APIs",
        parameter_only=("status", "query"),
        value="inactive",
    ),
]

API_ENTRY_LIST_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "API Catalog List",
        value={
            "count": 2,
            "next": None,
            "previous": None,
            "results": [
                {
                    "id": 1,
                    "name": "ISDA SIMM API",
                    "subdomain_url": "lionel-feliho-isda-simm.com",
                    "description": "Calculation API for SIMM margin and sensitivity aggregation.",
                    "docs_url": "https://lionel-feliho-isda-simm.com/docs",
                    "github_url": "https://github.com/lionel-feliho/isda-simm-api",
                    "status": "active",
                    "created_at": "2026-03-01T07:00:00Z",
                    "updated_at": "2026-03-01T07:00:00Z",
                }
            ],
        },
        response_only=True,
    ),
    OpenApiExample(
        "Filtered Empty API List",
        value={"count": 0, "next": None, "previous": None, "results": []},
        response_only=True,
    ),
]

API_ENTRY_LIST_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Invalid Status Filter",
        value={"status": ["Select a valid choice. retired is not one of the available choices."]},
        response_only=True,
    ),
    OpenApiExample(
        "Invalid Page",
        value={"detail": "Invalid page."},
        response_only=True,
    ),
]

API_ENTRY_RETRIEVE_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Active API Detail",
        value={
            "id": 1,
            "name": "ISDA SIMM API",
            "subdomain_url": "lionel-feliho-isda-simm.com",
            "description": "Calculation API for SIMM margin and sensitivity aggregation.",
            "docs_url": "https://lionel-feliho-isda-simm.com/docs",
            "github_url": "https://github.com/lionel-feliho/isda-simm-api",
            "status": "active",
            "created_at": "2026-03-01T07:00:00Z",
            "updated_at": "2026-03-01T07:00:00Z",
        },
        response_only=True,
    ),
    OpenApiExample(
        "Inactive API Detail (Admin View)",
        value={
            "id": 3,
            "name": "RWA API",
            "subdomain_url": "lionel-feliho-rwa.com",
            "description": "RWA metrics and decomposition API.",
            "docs_url": "https://lionel-feliho-rwa.com/docs",
            "github_url": "https://github.com/lionel-feliho/rwa-api",
            "status": "inactive",
            "created_at": "2026-03-02T08:00:00Z",
            "updated_at": "2026-03-02T08:00:00Z",
        },
        response_only=True,
    ),
]

API_ENTRY_SUCCESS_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Created API Entry",
        value={
            "id": 3,
            "name": "RWA API",
            "subdomain_url": "lionel-feliho-rwa.com",
            "status": "inactive",
        },
        response_only=True,
    ),
    OpenApiExample(
        "Updated API Entry",
        value={
            "id": 3,
            "name": "RWA API",
            "subdomain_url": "lionel-feliho-rwa.com",
            "status": "active",
        },
        response_only=True,
    ),
]

API_ENTRY_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Validation Error",
        value={"subdomain_url": ["API entry with this subdomain url already exists."]},
        response_only=True,
    ),
    OpenApiExample(
        "Permission Error",
        value={"detail": "Authentication credentials were not provided."},
        response_only=True,
    ),
]

API_ENTRY_VALIDATION_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Duplicate Domain",
        value={"subdomain_url": ["API entry with this subdomain url already exists."]},
        response_only=True,
    ),
    OpenApiExample(
        "Invalid URL",
        value={"docs_url": ["Enter a valid URL."]},
        response_only=True,
    ),
]

API_ENTRY_PERMISSION_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Auth Required",
        value={"detail": "Authentication credentials were not provided."},
        response_only=True,
    ),
    OpenApiExample(
        "Role Missing",
        value={"detail": "You do not have permission to perform this action."},
        response_only=True,
    ),
]

API_ENTRY_RETRIEVE_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Invalid ID Format",
        value={"id": ["ID must be a positive integer."]},
        response_only=True,
    ),
    OpenApiExample(
        "Not Found",
        value={"detail": "Not found."},
        response_only=True,
    ),
]

API_ENTRY_DELETE_SUCCESS_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Delete Success",
        value={"detail": "Deleted successfully."},
        response_only=True,
    ),
    OpenApiExample(
        "Delete Success (Admin)",
        value={"detail": "Deleted successfully."},
        response_only=True,
    ),
]

API_ENTRY_DELETE_ERROR_RESPONSE_EXAMPLES = [
    OpenApiExample(
        "Invalid ID Format",
        value={"id": ["ID must be a positive integer."]},
        response_only=True,
    ),
    OpenApiExample(
        "Permission Error",
        value={"detail": "You do not have permission to perform this action."},
        response_only=True,
    ),
]
