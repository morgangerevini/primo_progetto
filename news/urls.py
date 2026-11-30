from django.urls import path
from news.views import home, articoloDetailView, giornalistaDetailView, listaArticoli, queryBase

app_name = 'news'

urlpatterns = [
    path('home', home, name="home"),
    path("articoli/<int:pk>", articoloDetailView, name="articolo_detail"),
    path("giornalisti/<int:pk>", giornalistaDetailView, name="giornalista_detail"),
    path("lista_articoli/", listaArticoli, name="lista_articoli"),
    path("query/", queryBase, name="query"),
]