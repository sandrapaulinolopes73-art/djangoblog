from django.urls import path
from .views.home import home
from .views.detalhe import detalhe
from .views.sobre import sobre
from .views.contato import contato

urlpatterns = [
    path("", home, name="home"),
    path("artigo/<int:id>/", detalhe, name="detalhe"),
    path("sobre/", sobre, name="sobre"),
    path("contato/", contato, name="contato"),
]
