from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    # Página inicial do CyberGuard
    path('', TemplateView.as_view(template_name='index.html'), name='home'),

    # Administração
    path('admin/', admin.site.urls),

    # Aplicativo de alunos
    path('', include('alunos.urls')),

    path('acesso/', include('acesso.urls')),
]