# Projeto 1: maior ou menor de idade
from datetime import date

hoje = date.today()  # pega a data de hoje no computador

# Passo 1: perguntar o nome
nome = input("Qual é o seu nome? ")

# Passo 2: perguntar a data de nascimento (int transforma o texto em número)
dia = int(input("Dia em que você nasceu: "))
mes = int(input("Mês em que você nasceu (1 a 12): "))
ano = int(input("Ano em que você nasceu: "))

# Passo 3: calcular a idade
idade = hoje.year - ano

# Melhoria do professor: se o aniversário deste ano ainda não chegou, tira 1
if mes > hoje.month or (mes == hoje.month and dia > hoje.day):
    idade = idade - 1

# Passo 4: decidir e mostrar
if idade >= 18:
    print(f"{nome}, você tem {idade} anos e é maior de idade.")
else:
    print(f"{nome}, você tem {idade} anos e é menor de idade.")
