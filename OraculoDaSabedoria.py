"""Oraculo da Sabedoria - Um programa que responde a perguntas com sabedoria e humor."""

print("Bem-vindo ao Oráculo da Sabedoria!")
print("Faça uma pergunta e o Oráculo responderá com sabedoria e humor.")
print("Digite 'n' para sair.\n")


while True:
    resposta = input("Digite um assunto sobre programação: ")
    
    if resposta.lower() == "n":
        print("Obrigado por usar o Oráculo da Sabedoria! Até a próxima!")
        break

    match resposta.lower():
        case "python":
            print("Python é como um canivete suíço: versátil, poderoso e fácil")
            
        case "javascript":
            print("JavaScript é como um artista: criativo, dinâmico e sempre em movimento.")
        
        case _:
            print("Desculpe, não tenho informações sobre esse assunto.")
        
    print()
        