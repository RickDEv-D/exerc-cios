"""Quiz de perguntas e respostas"""

print("Bem-vindo ao Quiz de Perguntas e Respostas!")
print("Responda às perguntas e teste seus conhecimentos.")
print("Digite 'n' para sair.\n")

gabarito = [
    ["Qual é a capital da França?", "Paris"],
    ["Qual é o maior planeta do sistema solar?", "Júpiter"],
    ["Quem pintou a Mona Lisa?", "Leonardo da Vinci"]
]

acertos = 0;
for gabarito in gabarito:
    pergunta = input(gabarito[0] + " ")
    if pergunta.lower() == "n":
        print(f"Obrigado por participar do Quiz! Até a próxima!")
        break
    elif pergunta.lower() == gabarito[1].lower():
        acertos += 1
        print(f"Você acertou! Você tem {acertos} ponto(s).")
    else:
        print(f"Resposta incorreta. A resposta correta é: {gabarito[1]}. Você tem {acertos} ponto(s).")
    

    total_perguntas = len(gabarito)
    if acertos >= total_perguntas:
        print("Parabéns! Você acertou todas as perguntas!")
    else:
        print(f"Você respondeu {acertos} de {total_perguntas} perguntas corretamente.\n")    