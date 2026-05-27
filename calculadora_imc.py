nome = input('digite seu nome: ')
peso = float(input('digite seu peso: '))
altura =float(input('digite sua altura: '))
imc = peso / altura ** 2

"f-strings"
linha_1 = f'{nome} tem {altura:.2f} de altura,'
linha_2 = f'pesa {peso:1f} quilos e seu imc é'
linha_3 = f'{imc:.2f}'

print(linha_1)
print(linha_2)
print(linha_3)

