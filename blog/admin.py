from django.contrib import admin
from .models import Post, Contato


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = (
        "titulo",
        "categoria",
        "autor",
        "status",
        "data_criacao",
    )

    list_filter = (
        "categoria",
        "status",
        "data_criacao",
    )

    search_fields = (
        "titulo",
        "subtitulo",
        "conteudo",
    )

    list_editable = ("status",)

    readonly_fields = (
        "data_criacao",
        "data_atualizacao",
    )

    ordering = ("-data_criacao",)


@admin.register(Contato)
class ContatoAdmin(admin.ModelAdmin):

    list_display = (
        "nome",
        "email",
        "assunto",
        "data_envio",
    )

    search_fields = (
        "nome",
        "email",
        "assunto",
    )

    readonly_fields = ("data_envio",)
