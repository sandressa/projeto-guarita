from django.contrib import admin
from django.urls import path, include
from alunos import views # Importa as funções do app alunos

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Rotas do app alunos (gerar e validar antigos)
    path('', include('alunos.urls')),
    
    # Rotas do app acesso (se estiver usando)
    path('acesso/', include('acesso.urls')),
    
    
    path('scanner/', views.scanner_view, name='scanner'),
    path('api/validar/', views.api_validar_qr, name='api_validar_qr'),
]
