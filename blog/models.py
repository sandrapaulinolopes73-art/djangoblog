from django.db import models


class Post(models.Model):

    STATUS_CHOICES = [
        ("rascunho", "Rascunho"),
        ("publicado", "Publicado"),
    ]

    CATEGORIA_CHOICES = [
        ("historia", "História e cultura das tranças"),
        ("box_braids", "Box Braids"),
        ("fulani", "Fulani Braids"),
        ("gypsy_boho", "Gypsy e Boho Braids"),
        ("nago", "Nagô e tranças desenhadas"),
        ("cuidados", "Cuidados e manutenção"),
        ("tendencias", "Tendências e inspirações"),
        ("dicas", "Dicas profissionais"),
    ]

    titulo = models.CharField(max_length=200)
    subtitulo = models.CharField(max_length=300, blank=True)

    categoria = models.CharField(
        max_length=20,
        choices=CATEGORIA_CHOICES,
        default="dicas",
    )

    conteudo = models.TextField()

    imagem = models.ImageField(
        upload_to="posts/",
        blank=True,
        null=True,
    )

    autor = models.CharField(
        max_length=100,
        default="SS Tranças Studio",
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="rascunho",
    )

    data_criacao = models.DateTimeField(auto_now_add=True)
    data_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.titulo

    class Meta:
        ordering = ["-data_criacao"]
        verbose_name = "Artigo"
        verbose_name_plural = "Artigos"


class Contato(models.Model):

    nome = models.CharField(max_length=100)
    email = models.EmailField()
    assunto = models.CharField(max_length=200)
    mensagem = models.TextField()
    data_envio = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome

    class Meta:
        ordering = ["-data_envio"]
        verbose_name = "Mensagem de contato"
        verbose_name_plural = "Mensagens de contato"
