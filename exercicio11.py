# 11 - Altere o programa anterior para mostrar no final a soma dos números.
soma = 0
n1 = int(input(f'Digite o 1º numero: '))
n2 = int(input(f'Digite o 2º numero: '))
for i in range (n1+1, n2):
    print(i, end= '  ')
    soma = soma + i

print(f'A soma dos numeros digitados é: {soma}')

    