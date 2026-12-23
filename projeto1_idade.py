# Projeto 1: maior ou menor de idade
from datetime import date

hoje = date.today()  # pega a data de hoje no computador


# Pergunta um número e só aceita se estiver entre o menor e o maior
def perguntar_numero(pergunta, menor, maior):
    while True:
        try:
            numero = int(input(pergunta))
        except ValueError:
            print("Digite só números.")
            continue  # volta para o começo do while e pergunta de novo

        if menor <= numero <= maior:
            return numero
        print(f"Digite um número de {menor} a {maior}.")


# Passo 1: perguntar o nome
nome = input("Qual é o seu nome? ")

# Passo 2: perguntar a data de nascimento
dia = perguntar_numero("Dia em que você nasceu: ", 1, 31)
mes = perguntar_numero("Mês em que você nasceu (1 a 12): ", 1, 12)
ano = perguntar_numero("Ano em que você nasceu: ", 1900, hoje.year)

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
