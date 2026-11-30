from django.urls import path
from news.views import home, articoloDetailView, giornalistaDetailView, listaArticoli, listaGiornalisti, queryBase, index

app_name = 'news'

urlpatterns = [
    path('home', home, name="home"),
    path("articoli/<int:pk>", articoloDetailView, name="articolo_detail"),
    path("giornalisti/<int:pk>", giornalistaDetailView, name="giornalista_detail"),
    path("giornalisti/", giornalistaDetailView, name="giornalista_detail"),
    path("lista_articoli/", listaArticoli, name="lista_articoli"),
    path("lista_giornalista/", listaGiornalisti, name="lista_giornalisti"),
    path("query/", queryBase, name="query"),
    path("", index, name="indice"),
]