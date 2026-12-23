# Projeto 2: adivinhe o número
import random

sorteio = random.randint(0, 50)  # sorteia de 0 a 50, com os dois incluídos
palpite = 999                    # começa diferente do sorteio, para entrar no while
tentativas = 0

print("Sorteei um número de 0 a 50. Tente adivinhar!")

while palpite != sorteio:
    palpite = int(input("Seu palpite: "))
    tentativas = tentativas + 1

    # Melhoria do professor: avisar se está perto ou longe
    distancia = abs(palpite - sorteio)  # abs tira o sinal de menos
    if distancia == 0:
        print(f"Parabéns, você acertou! Tentativas: {tentativas}")
    elif distancia <= 5:
        print("Errou, mas está perto!")
    else:
        print("Errou, está longe.")
