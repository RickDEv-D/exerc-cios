"""Número secreto"""

print("Bem-vindo ao jogo do número secreto!")

numero_secreto = 42;
tentativas = 6;
numeros_digitados = [];

print("Tente adivinhar o número secreto entre 1 e 80.")

while True:
    palpite = int(input(f"Digite seu palpite:"));
    if palpite in numeros_digitados:
        print(f"Você já tentou esse número antes! Tente um número diferente.");
        continue;
    numeros_digitados.append(palpite);
    
    if palpite == numero_secreto:
        print(f"Parabéns! Você acertou o número secreto é: {numero_secreto} !");
        break;
    else:
        tentativas -= 1;
    if tentativas > 0:    
        print(f"Número errado! Tente novamente.")
       
        print(f"Você tem {tentativas} tentativas restantes.")
    else:
        print(f"Game Over! O número secreto era: {numero_secreto}.")
        break;    

