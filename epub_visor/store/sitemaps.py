from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import BlogArticle, Libro


class StaticViewSitemap(Sitemap):
    changefreq = 'weekly'
    priority = 0.9

    def items(self):
        return ['home']

    def location(self, item):
        return reverse(item)


class BlogSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.7

    def items(self):
        return BlogArticle.objects.filter(publicado=True)

    def location(self, obj):
        return reverse('blog_detail', args=[obj.pk])


class LibroSitemap(Sitemap):
    changefreq = 'monthly'
    priority = 0.6

    def items(self):
        return Libro.objects.filter(publicado=True).exclude(payhip_url='').exclude(payhip_url__isnull=True).order_by('pk')

    def location(self, obj):
        return obj.get_absolute_url()
