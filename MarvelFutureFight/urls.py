from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from characters import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),  # dashboard utama
    path('uniforms/', views.uniform_list, name='uniform_list'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
