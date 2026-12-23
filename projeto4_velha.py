# Projeto 4: jogo da velha para dois jogadores

# O tabuleiro é uma lista com 9 casas, numeradas de 0 a 8
tabuleiro = ["0", "1", "2", "3", "4", "5", "6", "7", "8"]

# Todas as formas de ganhar: 3 linhas, 3 colunas e 2 diagonais
VITORIAS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6],
]


def mostrar():
    print()
    print(f" {tabuleiro[0]} | {tabuleiro[1]} | {tabuleiro[2]}")
    print("---+---+---")
    print(f" {tabuleiro[3]} | {tabuleiro[4]} | {tabuleiro[5]}")
    print("---+---+---")
    print(f" {tabuleiro[6]} | {tabuleiro[7]} | {tabuleiro[8]}")
    print()


# Desafio do professor: descobrir se alguém ganhou
def ganhou(jogador):
    for a, b, c in VITORIAS:
        if tabuleiro[a] == jogador and tabuleiro[b] == jogador and tabuleiro[c] == jogador:
            return True
    return False


jogador = ""
while jogador != "X" and jogador != "O":
    jogador = input("Quem começa, X ou O? ").upper()

jogadas = 0
vencedor = ""

while jogadas < 9 and vencedor == "":
    mostrar()
    casa = input(f"Vez do {jogador}. Escolha uma casa: ")

    # Só aceita um número que ainda esteja no tabuleiro
    if casa not in tabuleiro or casa == "X" or casa == "O":
        print("Essa casa não vale. Tente outra.")
        continue

    tabuleiro[int(casa)] = jogador
    jogadas = jogadas + 1

    if ganhou(jogador):
        vencedor = jogador
    elif jogador == "X":
        jogador = "O"
    else:
        jogador = "X"

mostrar()
if vencedor != "":
    print(f"O {vencedor} ganhou!")
else:
    print("Deu velha!")
