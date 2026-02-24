i = 0
idade = 0
cond1 = 0
cond2 = 0
maior = 0
soma = 0

while i>= 0  and idade >= 0:
    idade = int(input("\nInforme a idade de um dos trabalhadores: "))
    if idade >= 0:
        tempo = int(input("Informe o tempo de contribuição (em anos) do mesmo: "))
        salario = float(input("Informe o salário do mesmo: "))

        soma = soma + idade

        if i == 0:
                menor = tempo
        else:
            if tempo < menor:
                menor = tempo 

        if idade > 30 or salario > 10000:
            cond1 = cond1 + 1

        if idade > 40 and idade < 60 and tempo > 15:
            cond2 = cond2 + 1

        if salario > maior and (tempo > 20):
            maior = salario

        i = i + 1

media = soma / i
percent = percent = ((cond2 * 100) / i)

print(f"\nA média de idade é: {media}")
print(f"O menor tempo de contribuição registrado é: {menor}")
print(f"A quantidade de trabalhadores com mais de 30 anos de contribuição ou que recebam um salário superior a R$ 10.000,00 é: {cond1}")
print(f"O percentual de trabalhadores com idade entre 40 e 60 anos e que possuem mais de 15 anos de contribuição é: {percent}")
print(f"O maior salário recebido entre os trabalhadores com mais de 20 anos de contribuição é: {maior}")
    