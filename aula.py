nota = int(input("Digite a nota do aluno: "))

if nota >= 7:
    print("Aprovado")
else: 
    if nota >= 5:
        print("Recuperação")
    else:
        print("Reprovado")