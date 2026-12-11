from django.shortcuts import render, get_object_or_404
from blog.models import Post


def detalhe(request, id):
    artigo = get_object_or_404(Post, id=id, status="publicado")

    return render(request, "blog/detalhe.html", {"artigo": artigo})
