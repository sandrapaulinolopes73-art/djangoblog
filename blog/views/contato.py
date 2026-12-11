
from django.shortcuts import render, redirect
from django.contrib import messages
from blog.models import Contato


def contato(request):

    if request.method == 'POST':

        nome = request.POST.get('nome', '').strip()
        email = request.POST.get('email', '').strip()
        assunto = request.POST.get('assunto', '').strip()
        mensagem = request.POST.get('mensagem', '').strip()

        if nome and email and assunto and mensagem:

            Contato.objects.create(
                nome=nome,
                email=email,
                assunto=assunto,
                mensagem=mensagem
            )

            messages.success(
                request,
                'Sua mensagem foi enviada com sucesso!'
            )

            return redirect('contato')

        else:
            messages.error(
                request,
                'Preencha todos os campos.'
            )

    return render(request, 'blog/contato.html')
