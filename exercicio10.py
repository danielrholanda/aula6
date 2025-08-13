"""10 - Faça um programa que receba dois números inteiros e gere os números inteiros 
que estão no intervalo compreendido por eles.
"""
soma = 0
n1 = int(input(f'Digite o 1º numero: '))
n2 = int(input(f'Digite o 2º numero: '))
for i in range (n1+1, n2):
    print(i, end= '  ')
    soma = soma + i

print(f'A soma dos numeros digitados é: {soma}')

    