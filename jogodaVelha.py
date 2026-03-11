# Jogo da Velha em Python
# Autor: RickDev-D
# Data: 08/03/2026
# Descrição: Este é um jogo da velha simples implementado em Python. O jogo é jogado por dois jogadores, 'X' e 'O', que alternam suas jogadas. O objetivo é ser o primeiro a alinhar três de seus símbolos em uma linha, coluna ou diagonal. O


""" código inclui funções para exibir o tabuleiro, realizar jogadas e verificar se há um vencedor. O jogo continua até que um jogador vença ou o tabuleiro esteja cheio, resultando em um empate."""
tabuleiro = [
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' '],
]

jogador = 'X';
""" Função para exibir o tabuleiro """
def exibeTabuleiro():
    for linha in tabuleiro:
        print(f'|'.join(linha));
        print('-'*5);

""" Função para realizar uma jogada e retornar o próximo jogador """
def jogada(linha, coluna):
    if not 0 <= linha <= 2 or not 0 <= coluna <= 2 or tabuleiro[linha][coluna] != ' ':
        print('Linha inválida.');
        return jogador;
    tabuleiro[linha][coluna] = jogador;

    return 'O' if jogador == 'X' else 'X';


def verificarVencedor():
    """ Verificar linhas """
    for linha in range (3):
        if(
           tabuleiro[linha][0] != ' ' and 
           tabuleiro[linha][0] == tabuleiro[linha][1] and
           tabuleiro[linha][0] == tabuleiro[linha][2] 
        ):
             print(f'{tabuleiro[linha][0]} venceu!');
             return True;

    """ Verificar colunas """
    for coluna in range (3):
        if(
           tabuleiro[0][coluna] != ' ' and 
           tabuleiro[0][coluna] == tabuleiro[1][coluna] and
           tabuleiro[0][coluna] == tabuleiro[2][coluna] 
        ):
             print(f'{tabuleiro[0][coluna]} venceu!');
             return True;
    """ Verificar diagonais """
    if(
        tabuleiro[1][1] !=' ' and
        (
            (
            tabuleiro[0][0] == tabuleiro[1][1] and
            tabuleiro[0][0] == tabuleiro[2][2]
        ) or
            (
            tabuleiro[0][2] == tabuleiro[1][1] and
            tabuleiro[1][1] == tabuleiro[2][0]
        )
    )
    ):
        print(f'{tabuleiro[1][1]} venceu!');
        return True;
    return False;

""" Deu empate se não houver mais espaços vazios no tabuleiro e nenhum vencedor for encontrado """
def verificarEmpate():
    for linha in range (3):
     for coluna in range(3):
        if tabuleiro[linha][coluna] == ' ':
            return False
        print('Deu empate!');
        return True;


""" Loop principal do jogo """
while True:
    try:
        print(f'Está na vez do jogador: {jogador}');
        linha = int(input('Digite a linha: '));
        coluna = int(input('Digite a coluna: '));
        jogador = jogada(linha, coluna);
    except (ValueError, IndexError):
        print('Entrada inválida, por favor digite um número inteiro para linha e coluna.');
    exibeTabuleiro();

    """ Verificar se há um vencedor após cada jogada """
    if verificarVencedor() or verificarEmpate():
        break;          