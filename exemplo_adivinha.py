import os

"""Adivinhar o número - Exemplo corrigido"""

print("Bem-vindo ao jogo de adivinhação!")
print("Pense em um número entre 1 e 10, e eu tentarei adivinhar.")

numero = 1
adivinhou = False

while numero <= 10:
    palpite = input(f"O número é {numero}? (s/n): ").lower()
    
    if palpite == 's':
        print(f"Acertei! O número é {numero}.")
        adivinhou = True
        break
    elif palpite == 'n':
        numero += 1
    else:
        print("Resposta inválida. Por favor, responda com 's' para sim ou 'n' para não.")

if not adivinhou:
    print("Não consegui adivinhar o número. Talvez não esteja entre 1 e 10?")