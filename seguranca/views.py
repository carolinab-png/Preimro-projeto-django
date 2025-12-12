from django.shortcuts import render 
from django.http import HttpResponse 
from django.core.exceptions import ObjectDoesNotExist # Importar para tratar erro
from .models import Usuario 

def cadastro(request):
    if request.method == 'GET':
        return HttpResponse('<h1>MENSAGEM DE TESTE: ROTA ESTÁ FUNCIONANDO!</h1>')    
    elif request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        
        novo_usuario = Usuario(email=email, senha=senha)
        novo_usuario.save()
        
        return HttpResponse(f'Usuário {email} cadastrado com sucesso! Faça login.')


def login_user(request):
    if request.method == 'GET':
        # Exibe a página de login
        return render(request, 'login.html')
    
    elif request.method == 'POST':
        # 1. Obter os dados do formulário
        email_form = request.POST.get('email')
        senha_form = request.POST.get('senha')
        
        try:
            # 2. Tenta encontrar o usuário pelo email
            # Se o usuário não existir, o Django lança ObjectDoesNotExist
            usuario = Usuario.objects.get(email=email_form)
            
            # 3. Verifica a senha (em um projeto real, a senha seria criptografada!)
            if usuario.senha == senha_form:
                # 4. Sucesso no Login
                return HttpResponse(f'Bem-vindo, {usuario.email}! Login realizado com sucesso.')
            else:
                # 5. Erro: Senha Incorreta
                return HttpResponse('Erro: Senha incorreta.')
        
        except ObjectDoesNotExist:
            # 6. Erro: Usuário não encontrado
            return HttpResponse('Erro: Usuário não cadastrado.')