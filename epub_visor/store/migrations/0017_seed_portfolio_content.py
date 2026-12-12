# Generated manually

from django.db import migrations


def seed_portfolio(apps, schema_editor):
    AboutMe = apps.get_model('store', 'AboutMe')
    ContactInfo = apps.get_model('store', 'ContactInfo')
    Project = apps.get_model('store', 'Project')
    Service = apps.get_model('store', 'Service')
    Testimonial = apps.get_model('store', 'Testimonial')

    for a in AboutMe.objects.all():
        changed = False
        if not a.hero_subtitle:
            a.hero_subtitle = 'Dashboards, automatización y análisis de datos para tomar mejores decisiones.'
            changed = True
        if not a.foto_url:
            a.foto_url = '/static/logo.jpg'
            changed = True
        if not a.titulo:
            a.titulo = 'Analista de Datos'
            changed = True
        if changed:
            a.save()

    for c in ContactInfo.objects.all():
        if not c.mensaje_bienvenida:
            c.mensaje_bienvenida = '¿Tienes un proyecto o necesitas claridad con tus datos? Escríbeme y te respondo con una propuesta concreta.'
            c.save()

    project_images = {
        'Dashboard de Ventas para E-commerce': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=80',
        'Automatización de Reporte Financiero Mensual': 'https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=1200&q=80',
        'Análisis de Segmentación de Clientes': 'https://images.unsplash.com/photo-1526628953301-3e589a6a8b74?auto=format&fit=crop&w=1200&q=80',
        'Experto en SEO Local': 'https://images.unsplash.com/photo-1477013743164-ffc3a5e556da?auto=format&fit=crop&w=1200&q=80',
        'Análisis de Estadísticas y Probabilidades de Fútbol': 'https://images.unsplash.com/photo-1529900748604-07564a03e7a6?auto=format&fit=crop&w=1200&q=80',
        'Portafolio Profesional Data Analyst': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=80',
    }
    for titulo, img in project_images.items():
        Project.objects.filter(titulo=titulo, imagen_url='').update(imagen_url=img)

    Service.objects.filter(publicado=True).exclude(titulo__in=[
        'Dashboard Power BI', 'Automatización de reportes', 'Análisis de datos', 'SEO Local', 'Estadísticas y probabilidad de fútbol'
    ]).update(publicado=False)

    services = [
        ('Dashboard Power BI', 'Dashboards interactivos para visualizar KPIs y tomar decisiones en tiempo real.', '📊', 1),
        ('Automatización de reportes', 'Automatizo reportes con Excel/Python para ahorrar tiempo y reducir errores.', '⚙️', 2),
        ('Análisis de datos', 'Exploro tus datos para encontrar patrones, insights y oportunidades de mejora.', '🔎', 3),
        ('SEO Local', 'Mejoro tu visibilidad en Google Maps y búsqueda local para atraer clientes de tu zona.', '📍', 4),
        ('Estadísticas y probabilidad de fútbol', 'Modelado estadístico de partidos para estimar probabilidades y tendencias.', '⚽', 5),
    ]
    for titulo, desc, icono, orden in services:
        obj, created = Service.objects.get_or_create(titulo=titulo, defaults={
            'descripcion': desc, 'icono': icono, 'orden': orden, 'publicado': True,
        })
        if not created:
            obj.descripcion = desc
            obj.icono = icono
            obj.orden = orden
            obj.publicado = True
            obj.save()

    if not Testimonial.objects.filter(publicado=True).exists():
        Testimonial.objects.create(
            nombre='Cliente de análisis de datos',
            cargo='Proyecto de dashboard',
            texto='Entregó un dashboard claro que facilitó el seguimiento de indicadores y la toma de decisiones.',
            publicado=True,
            orden=1,
        )


def noop(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0016_portfolio_improvements'),
    ]

    operations = [
        migrations.RunPython(seed_portfolio, noop),
    ]
