from django.conf import settings
from django.contrib import admin
from django.urls import path

from taxi import views

urlpatterns = [
    # Admin manzili settings.py dagi ADMIN_URL dan olinadi (standart: "admin/")
    path(settings.ADMIN_URL, admin.site.urls),
    path("", views.home, name="home"),
    path("qarshidan-navoiyga/", views.route, {"slug": "qarshidan-navoiyga"}, name="qarshi-navoiy"),
    path("navoiydan-qarshiga/", views.route, {"slug": "navoiydan-qarshiga"}, name="navoiy-qarshi"),
    path("robots.txt", views.text_page("taxi/robots.txt", "text/plain")),
    path("llms.txt", views.text_page("taxi/llms.txt", "text/plain; charset=utf-8")),
    path("sitemap.xml", views.text_page("taxi/sitemap.xml", "application/xml")),
]