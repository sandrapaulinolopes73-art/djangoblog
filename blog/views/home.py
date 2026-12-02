
# blog/views/home.py

from django.shortcuts import render
from django.db.models import Q
from blog.models import Post


def home(request):

    # Recebe o termo digitado na busca
    busca = request.GET.get('q', '').strip()

    # Busca somente postagens ativas
    posts = Post.objects.filter(
        is_active=True
    )

    # Pesquisa no título, resumo e conteúdo
    if busca:
        posts = posts.filter(
            Q(title__icontains=busca) |
            Q(summary__icontains=busca) |
            Q(textbody__icontains=busca)
        )

    # Ordena pelas postagens mais recentes
    posts = posts.order_by('-created_at')

    return render(
        request,
        'home.html',
        {
            'posts': posts,
            'total_posts': posts.count(),
            'show_aside': False,
            'busca': busca,
        }
    )
