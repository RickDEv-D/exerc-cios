"""Adivinhe a cor"""


print('Bem-vindo ao jogo de adivinhar a cor!')
print('Pense em uma cor entre vermelho, verde e azul, e eu tentarei adivinhar.')
cores = ['vermelho', 'verde', 'azul', 'amarelo', 'roxo', 'laranja']
adivinhou = False

for cor in cores:
    palpite = input(f'A cor é {cor}? (s/n): ').lower()
    
    if palpite == 's':
        print(f'Acertei! A cor é {cor}.')
        adivinhou = True
        break
    elif palpite != 'n':
        print("Resposta inválida. Por favor, responda com 's' para sim ou 'n' para não.")
        adivinhou = False;
        break
        
if not adivinhou:
    print("Não consegui adivinhar a cor.")
    
        