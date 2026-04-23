from django.contrib import admin
from django.urls import path
from inicio import views
from registros import views as views_registros
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    # Rutas de la App Registros (Datos de DB)
    path('', views_registros.registros, name="Principal"),
    path('registrar/', views_registros.registrar, name="Registrar"),
    path('consultarComentario/', views_registros.consultarComentarioContacto, name="Comentarios"),
    path('eliminarComentario/<int:id>/', views_registros.eliminarComentarioContacto, name="Eliminar"),

    # Rutas estáticas de la App Inicio
    path('contacto/', views.contacto, name="Contacto"),
    path('formulario/', views.formulario, name="Formulario"),
]

# Servir archivos media en entorno de desarrollo
if settings.DEBUG:
    from django.conf.urls.static import static
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)