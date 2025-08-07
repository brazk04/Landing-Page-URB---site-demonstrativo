from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.

def index(request):
    return render(request, 'index.html')

def landing(request):
    return render(request, 'landing.html')

def competicoes(request):
    return render(request, 'competicoes.html')

def historia(request):
    return render(request, 'historia.html')

def equipes(request):
    return render(request, 'equipes.html')


def contato(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        mensagem = request.POST.get('mensagem')

        assunto = f"Mensagem do site de: {nome}"
        corpo = f"Nome: {nome}\nEmail: {email}\nMensagem:\n{mensagem}"

        send_mail(
            assunto,
            corpo,
            settings.DEFAULT_FROM_EMAIL,  # de quem vai o e-mail (tem que configurar)
            [settings.CONTACT_EMAIL],     # pra quem vai (configura também)
            fail_silently=False,
        )

        return render(request, 'landing.html', {'mensagem_enviada': True})

    return render(request, 'landing.html')


