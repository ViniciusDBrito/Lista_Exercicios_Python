N = int(input("Informe um valor para N (número de nadadores): "))
M = int(input("Informe um valor para N (número de provas para cada um): "))
i = 0
x = 0
maiorP = 0
nomeM = ""

for i in range(0,N):
    nome = input("\nInforme o nome deste nadador: ")
    while x < M and x >= 0:
        prova = int(input("Informe o tempos de uma prova: "))
        if prova > maiorP:
            maiorP = prova
            nomeM = nome
        x = x + 1
    x = 0
    i = i + 1

print(f"\nPortanto, o vencedor (com o menor tempo em uma prova) é {nomeM} com {maiorP}")