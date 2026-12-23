# Projeto 2: adivinhe o número
import random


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


sorteio = random.randint(0, 50)  # sorteia de 0 a 50, com os dois incluídos
palpite = 999                    # começa diferente do sorteio, para entrar no while
tentativas = 0

print("Sorteei um número de 0 a 50. Tente adivinhar!")

while palpite != sorteio:
    palpite = perguntar_numero("Seu palpite: ", 0, 50)
    tentativas = tentativas + 1  # resposta inválida não conta como tentativa

    # Melhoria do professor: avisar se está perto ou longe
    distancia = abs(palpite - sorteio)  # abs tira o sinal de menos
    if distancia == 0:
        print(f"Parabéns, você acertou! Tentativas: {tentativas}")
    elif distancia <= 5:
        print("Errou, mas está perto!")
    else:
        print("Errou, está longe.")
