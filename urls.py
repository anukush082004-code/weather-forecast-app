# myproject/urls.py
from django.contrib import admin
from django.urls import path
from mainapp.views import weather_api, home

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/weather/", weather_api),
    path("", home, name="home"),
]