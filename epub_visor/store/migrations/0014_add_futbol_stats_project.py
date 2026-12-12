# Generated manually

from django.db import migrations


def add_futbol_project(apps, schema_editor):
    Project = apps.get_model('store', 'Project')
    Project.objects.get_or_create(
        titulo='Análisis de Estadísticas y Probabilidades de Fútbol',
        defaults={
            'descripcion': 'Modelado de datos de partidos para estimar probabilidades de resultados, goles y tendencias de equipos, apoyando decisiones basadas en datos.',
            'imagen_url': '',
            'url': '',
            'tecnologias': 'Python, Pandas, Estadística, Modelado probabilístico',
            'orden': 5,
            'publicado': True,
        },
    )


def remove_futbol_project(apps, schema_editor):
    Project = apps.get_model('store', 'Project')
    Project.objects.filter(titulo='Análisis de Estadísticas y Probabilidades de Fútbol').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0013_add_seo_local_project'),
    ]

    operations = [
        migrations.RunPython(add_futbol_project, remove_futbol_project),
    ]
