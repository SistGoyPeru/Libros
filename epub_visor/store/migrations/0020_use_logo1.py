from django.db import migrations

def use_logo1(apps, schema_editor):
    AboutMe = apps.get_model('store', 'AboutMe')
    for a in AboutMe.objects.all():
        if not a.foto_url or a.foto_url.endswith('/static/logo.jpg'):
            a.foto_url = '/static/logo1.jpg'
            a.save()

def noop(apps, schema_editor):
    pass

class Migration(migrations.Migration):
    dependencies = [('store', '0019_seed_project_results')]
    operations = [migrations.RunPython(use_logo1, noop)]
