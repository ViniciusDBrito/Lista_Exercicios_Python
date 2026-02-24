nome = ""
soma = 0
i = 0
maior = 0
y = 0
z = 0

while i >= 0 and nome != "fim":
    nome = input("\nInforme o nome da pessoa: ")
    if nome != "fim":
        idade = int(input("Informe a idade da pessoa: "))
        tempo = int(input("Informe o  tempo de exercício físico diário (em minutos): "))
        soma = soma + tempo
        if i == 0:
            menor = tempo
            nomeMenor = nome
        else:
            if tempo < menor:
                menor = tempo 
                nomeMenor = nome


        if tempo > maior and (tempo % 5 == 0):
            maior = tempo
            nomeMaior = nome

        if ((idade > 50) and (tempo > 60)):
            y = y + 1

        if (idade > 25) and (idade < 35) and (tempo > 90):
            z = z + 1

        i = i + 1

media = soma / i
perc = perc = ((z * 100) / i)
print(f"\nA média do tempo de exercicios é: {media}")
print(f"O menor tempo registrado é: {menor} de {nomeMenor}")
print(f"O maior tempo de exercício registrado dentre os valores múltiplos de 5 é : {maior} de {nomeMaior}")
print(f"A quantidade de pessoas com idade superior a 50 anos que realizam mais de 60 minutos é: {y}")
print(f"O percentual de pessoas com idade entre 25 e 35 anos (inclusive) que realizam mais de 90 minutos é {perc}%\n")