# Fundamentos de Python

Quatro programas de terminal propostos no módulo final do curso **Fundamentos de Programação com Linguagem Python** (IFSul, 40 horas), com as melhorias sugeridas pelo professor.

| Programa | O que faz | Melhoria incluída | Conceitos |
|---|---|---|---|
| [`projeto1_idade.py`](projeto1_idade.py) | Diz se a pessoa é maior ou menor de idade | Considera o dia e o mês do aniversário e pergunta de novo se a resposta não servir | datas, `if` / `else`, função, `try` / `except` |
| [`projeto2_adivinhe.py`](projeto2_adivinhe.py) | Sorteia um número de 0 a 50 e conta as tentativas | Avisa se o palpite está perto ou longe | `random`, `while`, contador |
| [`projeto3_palavra.py`](projeto3_palavra.py) | Mostra a palavra com uma letra maiúscula por vez | | `for`, fatiamento de texto |
| [`projeto4_velha.py`](projeto4_velha.py) | Jogo da velha para dois jogadores | Descobre quem ganhou e recusa casa ocupada | listas, funções |

## Como rodar

Precisa só do Python 3, sem instalar nada a mais.

```bash
git clone https://github.com/np904430-dot/fundamentos-python.git
cd fundamentos-python
python main.py
```

O `main.py` abre um menu para escolher o programa. Cada arquivo também roda sozinho, por exemplo `python projeto4_velha.py`.

## Exemplo

```text
Digite uma palavra: arara
Arara
aRara
arAra
araRa
ararA
```

## Limites conhecidos

- O programa 2 espera números. Se a pessoa digitar uma letra, ele para com erro. O programa 1 já trata isso com `try` / `except`, e levar a correção para o 2 é o próximo passo do estudo.
- O programa 1 confere dia, mês e ano separados, então ainda aceita datas que não existem, como 31 de fevereiro.

## Sobre

Desenvolvido com apoio do Claude Code, como material de estudo. As propostas dos projetos são do curso do IFSul.
