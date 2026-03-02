from django.db import migrations


def create_roles(apps, schema_editor):  # type: ignore[no-untyped-def]
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")

    model_codenames = ["article", "project", "projectimage", "apientry"]
    editor_actions = ["add", "change", "view"]
    admin_actions = ["add", "change", "delete", "view"]

    editor_group, _ = Group.objects.get_or_create(name="Editor")
    admin_group, _ = Group.objects.get_or_create(name="Admin")

    editor_permissions = Permission.objects.filter(
        codename__in=[f"{action}_{model}" for model in model_codenames for action in editor_actions]
    )
    admin_permissions = Permission.objects.filter(
        codename__in=[f"{action}_{model}" for model in model_codenames for action in admin_actions]
    )

    editor_group.permissions.set(editor_permissions)
    admin_group.permissions.set(admin_permissions)


def remove_roles(apps, schema_editor):  # type: ignore[no-untyped-def]
    Group = apps.get_model("auth", "Group")
    Group.objects.filter(name__in=["Admin", "Editor"]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("content", "0002_seed_api_entries"),
        ("auth", "0012_alter_user_first_name_max_length"),
    ]

    operations = [
        migrations.RunPython(create_roles, remove_roles),
    ]
