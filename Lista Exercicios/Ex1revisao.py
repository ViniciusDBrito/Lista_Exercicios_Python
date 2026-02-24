N = int(input("Informe a quantidade de temperaturas que irá informar: "))
i = 0
soma = 0
abx = 0
acm = 0

while i < N and N > 0:
    x = int(input("Informe qual a temperatura em Celcius: "))

    soma = soma + x
    if i == 0:
        maior = x
    else:
        if x > maior:
            maior = x

    if x < 0:
        abx = abx + 1

    if x > 35:
        acm = acm + 1

    i = i + 1

if N > 0:
    media = soma / N
    perc = ((acm * 100) / N)

if N > 0:
    print(f"\nA média das temperaturas é: {media}")
    print(f"A maior quantidade registrada é: {maior}")
    print(f"A quantidade de temperaturas abaixo de 0* Celcius é: {abx}")
    print(f"O percentual de temperaturas acima de 35* Celcius é: {perc}%\n")
else:
    print("\nNenhuma temperatura indicada (fim de programa).\n")


