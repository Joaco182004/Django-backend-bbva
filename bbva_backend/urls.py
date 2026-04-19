from django.contrib import admin
from django.urls import path
from api.views import generar_url_bbva  # ajusta si tu app no se llama "api"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('bbva/url/', generar_url_bbva),
]