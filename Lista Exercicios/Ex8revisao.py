palavra = input("\nInforme a palavra desejada para teste: ")
i = 0
max = len(palavra)
anter = ""
conf = False

while i <= max:
    i = anter
    if i == anter:
        print(palavra[i], end=" ")
        conf = True
        
    i = i + 1

if conf == False:
    print("\nNão há repetição de caracteres na string!\n")   