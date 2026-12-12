# Generated manually

from django.db import migrations


def add_seo_local_project(apps, schema_editor):
    Project = apps.get_model('store', 'Project')
    Project.objects.get_or_create(
        titulo='Experto en SEO Local',
        defaults={
            'descripcion': 'Optimización de presencia local en Google: perfil de negocio, posicionamiento en Maps y búsqueda local para atraer clientes de tu zona.',
            'imagen_url': '',
            'url': '',
            'tecnologias': 'SEO Local, Google Business Profile, Google Maps',
            'orden': 4,
            'publicado': True,
        },
    )


def remove_seo_local_project(apps, schema_editor):
    Project = apps.get_model('store', 'Project')
    Project.objects.filter(titulo='Experto en SEO Local').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0012_blogcomment'),
    ]

    operations = [
        migrations.RunPython(add_seo_local_project, remove_seo_local_project),
    ]
