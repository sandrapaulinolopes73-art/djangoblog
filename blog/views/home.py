from django.shortcuts import render
from blog.models import Post


def home(request):

    categoria_selecionada = request.GET.get("categoria")

    artigos = Post.objects.filter(status="publicado")

    if categoria_selecionada:
        artigos = artigos.filter(categoria=categoria_selecionada)

    artigos = artigos.order_by("-data_criacao")

    categorias = Post.CATEGORIA_CHOICES

    return render(
        request,
        "blog/home.html",
        {
            "artigos": artigos,
            "categorias": categorias,
            "categoria_selecionada": categoria_selecionada,
        },
    )
