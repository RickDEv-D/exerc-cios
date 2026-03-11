"""Encotre o tesouro escondido no mapa"""

tabuleiro =[
    
    [" "," "," "],
    [" "," "," "],
    [" "," "," "]
];

linha_tesouro = 2;
coluna_tesouro = 1;

def ViewTabuleiro():
    for linha in tabuleiro:
        print("|".join(linha));
        print("-" *5);


tentativas = 5

print("🚀 Caça ao Tesouro Espacial")
print("Encontre o 💎 escondido no tabuleiro 3x3.")
print("Use números de 0 a 2 para linha e coluna.")
print("Exemplo: linha 1, coluna 2")

for i in range(tentativas):
    linha = int(input(f"Digite a linha do tesouro (0, 1 ou 2): "))
    coluna = int(input(f"Digite a coluna do tesouro (0, 1 ou 2): "))
    print(f"Tentativas {i+1} de {tentativas}")
    
    if linha < 0 or linha > 2 or coluna < 0 or coluna > 2:
        print(f"❌ Coordenadas inválidas. Tente novamente.")
        continue

    if linha == linha_tesouro and coluna == coluna_tesouro:
        print(f"Parabéns! Você encontrou o tesouro!")
        tabuleiro[linha][coluna] = "💎"
        ViewTabuleiro()
        break
    else:
        if tabuleiro[linha][coluna] != " ":
            print(f"Você já tentou essa posição. Tente outra.")