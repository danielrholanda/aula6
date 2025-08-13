"""
2-Faça um programa que leia um nome de usuário e a sua senha e não aceite a senha igual
 ao nome do usuário, mostrando uma mensagem de erro e voltando a pedir as informações.

"""
while True:
    usuario = (input('Digite o nome do usuario: '))
    senha = (input('Digite a senha: '))
    if senha == usuario : 
        print('erro, voce digitou uma senha invalida')
    else:
        print('voce acertou')
        break    