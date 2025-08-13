"""
18 - Faça um programa que, dado um conjunto de N números, 
determine o menor valor, o maior valor e a soma dos valores.
"""

qtnumero = int(input(f'Digite a quantidade de numeros: '))
lista = []
for i in range(qtnumero):
     numero = int(input(f'Digite o {i+1}º numero'))
     lista.append(numero)
print("Ordem de entrada")     
print(lista)
print('Ordem inversa')
lista.reverse()
print(lista)
print(f'Maximo{max(lista)}')
print(f'Minimo{min(lista)}')
print(f'Ordenação: {sorted(lista)}')
