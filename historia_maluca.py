"""Conte uma história da Maluca, a personagem mais divertida do mundo!  """

print("Complete a história da Maluca, a personagem mais divertida do mundo!") 


while True:
    novamente = input("Quer jogar novamente? (s/n): ")
    if novamente == "s":
        print("Complete a história da Maluca, a personagem mais divertida do mundo!") 
        verbo = input("Digite um verbo: ")
        adjetivo = input("Digite um adjetivo: ")
        substantivo = input("Digite um substantivo: ")  
        historia = f"Era uma vez a Maluca, que adorava {verbo} coisas {adjetivo}. Um dia, ela encontrou um {substantivo} mágico que mudou sua vida para sempre!"    
        print(historia)
    elif novamente == "n":
        print("Obrigada por jogar!")
        break;