N = int(input("Informe um valor para N (número de saltadores): "))
M = int(input("Informe um valor para N (número de saltos para cada um): "))
i = 0
maiorS = 0
nomeM = ""

for i in range(0,N):
    nome = input("\nInforme o nome deste saltador: ")
    x = 0

    while x < M and x >= 0:
        salto = int(input("Informe o valor de um salto: "))
        if salto > maiorS:
            maiorS = salto
            nomeM = nome
        x = x + 1
    i = i + 1

print(f"\nPortanto, o vencedor (com o maior salto) é {nomeM} com {maiorS}")