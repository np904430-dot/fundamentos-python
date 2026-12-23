# Menu: escolhe qual projeto do Módulo 5 rodar
import runpy

print("1 - Maior ou menor de idade")
print("2 - Adivinhe o número")
print("3 - Uma letra em destaque por vez")
print("4 - Jogo da velha")

projetos = {
    "1": "projeto1_idade.py",
    "2": "projeto2_adivinhe.py",
    "3": "projeto3_palavra.py",
    "4": "projeto4_velha.py",
}

opcao = input("Qual projeto você quer rodar? ")

if opcao in projetos:
    runpy.run_path(projetos[opcao])
else:
    print("Essa opção não existe.")
