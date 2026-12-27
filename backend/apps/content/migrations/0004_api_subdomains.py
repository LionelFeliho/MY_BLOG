from django.db import migrations

PAIRS = (
    ("lionel-feliho-isda-simm.com", "simm.lionel-feliho.com"),
    ("lionel-feliho-rwa.com", "rwa.lionel-feliho.com"),
)


def move(apps, editor, reverse=False):
    entries = apps.get_model("content", "APIEntry").objects.using(editor.connection.alias)
    for old, new in PAIRS:
        src, dst = (new, old) if reverse else (old, new)
        if entries.filter(subdomain_url=dst).exists():
            raise RuntimeError("Review conflicting APIEntry before migration: " + dst)
        row = entries.select_for_update().get(subdomain_url=src)
        updates = {"subdomain_url": dst}
        if row.name == src:
            updates["name"] = dst
        elif row.name == dst:
            raise RuntimeError("Review partially updated API name: " + dst)
        if row.docs_url:
            prefix = "https://" + src + "/"
            if not row.docs_url.startswith(prefix):
                raise RuntimeError("Review nonstandard docs URL: " + src)
            updates["docs_url"] = "https://" + dst + "/" + row.docs_url[len(prefix):]
        if entries.filter(pk=row.pk, subdomain_url=src).update(**updates) != 1:
            raise RuntimeError("Concurrent change to APIEntry: " + src)


def forward(apps, editor):
    move(apps, editor)


def backward(apps, editor):
    move(apps, editor, reverse=True)


class Migration(migrations.Migration):
    dependencies = [("content", "0003_create_roles")]
    operations = [migrations.RunPython(forward, backward, atomic=True)]
