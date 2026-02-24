N = int(input("Informe um valor para N inteiro e positivo (quantidade de valores): "))
i = 0
maior = 0
conf1 = 0
conf2 = 1
conf3 = 0

if N > 0:
    while i < N:
        x = int(input("Informe um dos valores: "))
        if x >= maior:
            maior = x 
            conf1 = conf1 + 1

        if i == 0:
            menor = x
        else:
            if x <= menor:
                menor = x 
                conf2 = conf2 + 1

        if x == menor:
            conf3 = conf3 + 1

        i = i + 1

    if conf1 == N or conf3 == N:
        print("1 (ordem crescente)")   
    elif conf2 == N:
        print("2 (ordem decrescente)")   

else:
    ("Erro na leitura de dados.")