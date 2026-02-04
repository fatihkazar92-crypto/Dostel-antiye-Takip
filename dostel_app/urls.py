from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "Dostel Şantiye Takip"
admin.site.site_title = "Dostel Şantiye Takip"
admin.site.index_title = "Yönetim Paneli"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("santiye.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
