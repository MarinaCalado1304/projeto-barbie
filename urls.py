from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('cadastrar/', views.cadastrar_livro),
    path('listar/', views.listar_livros),
    path('consultar/', views.consultar_livro),
    path('resultado/', views.resultado_consulta),
    path('detalhes/<int:id>/', views.detalhes_livro),
    path('excluir/<int:id>/', views.excluir_livro),
    path('sobre/', views.sobre),
    path('contato/', views.contato),
]