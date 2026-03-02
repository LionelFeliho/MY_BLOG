from django.db import migrations


def seed_api_entries(apps, schema_editor):  # type: ignore[no-untyped-def]
    APIEntry = apps.get_model("content", "APIEntry")
    entries = [
        {
            "name": "lionel-feliho-isda-simm.com",
            "subdomain_url": "lionel-feliho-isda-simm.com",
            "description": "ISDA SIMM analytics and API catalog entry.",
            "docs_url": "https://lionel-feliho-isda-simm.com/docs",
            "github_url": "",
            "status": "active",
        },
        {
            "name": "lionel-feliho-rwa.com",
            "subdomain_url": "lionel-feliho-rwa.com",
            "description": "RWA platform and API catalog entry.",
            "docs_url": "https://lionel-feliho-rwa.com/docs",
            "github_url": "",
            "status": "active",
        },
    ]
    for entry in entries:
        APIEntry.objects.update_or_create(
            subdomain_url=entry["subdomain_url"],
            defaults=entry,
        )


def unseed_api_entries(apps, schema_editor):  # type: ignore[no-untyped-def]
    APIEntry = apps.get_model("content", "APIEntry")
    APIEntry.objects.filter(
        subdomain_url__in=["lionel-feliho-isda-simm.com", "lionel-feliho-rwa.com"]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("content", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_api_entries, unseed_api_entries),
    ]
