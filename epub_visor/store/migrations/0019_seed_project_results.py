# Generated manually
from django.db import migrations


def seed_results(apps, schema_editor):
    Project = apps.get_model('store', 'Project')
    results = {
        'Dashboard de Ventas para E-commerce': 'Visibilidad de KPIs y ventas en un solo panel.',
        'Automatización de Reporte Financiero Mensual': 'Menos trabajo manual y reportes listos cada mes.',
        'Análisis de Segmentación de Clientes': 'Segmentos claros para enfocar acciones comerciales.',
        'Experto en SEO Local': 'Más visibilidad en Google Maps y búsquedas locales.',
        'Análisis de Estadísticas y Probabilidades de Fútbol': 'Probabilidades y tendencias basadas en datos históricos.',
        'Portafolio Profesional Data Analyst': 'Presentación profesional de servicios y proyectos.',
    }
    for titulo, res in results.items():
        Project.objects.filter(titulo=titulo, resultado='').update(resultado=res)


def noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):
    dependencies = [('store', '0018_project_resultado')]
    operations = [migrations.RunPython(seed_results, noop)]
