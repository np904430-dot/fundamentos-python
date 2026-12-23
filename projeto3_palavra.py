# Projeto 3: uma letra em destaque por vez
palavra = input("Digite uma palavra: ").lower()

for i in range(len(palavra)):
    antes = palavra[:i]            # do começo até a letra i, sem incluir ela
    letra = palavra[i].upper()     # a letra i, em maiúscula
    depois = palavra[i + 1:]       # da letra seguinte até o fim
    print(antes + letra + depois)  # em textos, o + junta
