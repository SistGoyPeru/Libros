# Generated manually

from django.db import migrations


def add_opencode_tool(apps, schema_editor):
    Tool = apps.get_model('store', 'Tool')
    Tool.objects.get_or_create(
        nombre='OpenCode',
        defaults={
            'categoria': 'Inteligencia Artificial',
            'nivel': 5,
            'icono': '',
            'orden': 0,
        },
    )


def remove_opencode_tool(apps, schema_editor):
    Tool = apps.get_model('store', 'Tool')
    Tool.objects.filter(nombre='OpenCode').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0014_add_futbol_stats_project'),
    ]

    operations = [
        migrations.RunPython(add_opencode_tool, remove_opencode_tool),
    ]
