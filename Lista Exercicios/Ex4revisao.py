i = 0
renda = 0
soma = 0
cond1 = 0
cond2 = 0
maiorR = 0

while i>= 0  and renda >= 0:
    renda = int(input("\nInforme o valor da renda mensal: "))
    if renda >= 0:
        dividaT = int(input("Informe o valor total de suas dívidas: "))

        soma = soma + renda

        if i == 0:
                menor = dividaT
        else:
            if dividaT < menor:
                menor = dividaT 

        if  (dividaT > (renda / 2)) or dividaT > 20000:
            cond1 = cond1 + 1

        if (renda > 3000) and (renda < 8000) and (dividaT > (0.3 * renda)):
             cond2 = cond2 + 1

        if i == 0:
                menorR = renda
        else:
            if renda < menor:
                menorR = renda     
        if renda > maiorR:
            maiorR = renda

        i = i + 1

media = soma / i
dif = maiorR - menorR

print(f"\nA média das rendas mensais é: {media}")
print(f"O menor valor de dívida registrado é: {menor}")
print(f"A quantidade de pessoas que possuem dívidas superiores a 50% da sua renda mensal ou dívidas acima de R$ 20.000,00 é: {cond1}")
print(f"O percentual de pessoas que possuem renda mensal entre R$ 3.000,00 e R$ 8.000,00 e que têm dívidas superiores a 30% da sua renda é: {cond2}")
print(f"A diferença entre a maior e a menor renda mensal informada é: {dif}\n")