# Em um sistema de gestão, apenas usuários com o perfil "Administrador" podem acessar o painel de configurações. Peça ao usuário para digitar seu perfil e exiba se ele tem permissão ou não para acessar.

print("Bem vindo! Para acessar as configurações digete o seu perfil ")
perfil_do_usuario = input("Digete o seu perfil na impresa: ")
peril_de_acesso_admin = "Administrador"

if perfil_do_usuario == peril_de_acesso_admin:
    print("Acesso permitido")
else:
    print("Acesso negado")
