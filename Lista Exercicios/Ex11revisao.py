frase = input("Informe uma frase qualquer: ")
esp = input("Informe o simbulo especial desejado: ")
vogais = "aeiou"
i = 0
max = len(frase)

while i < max:
    if frase[i] not in vogais:
        print(frase[i], end ="")
    if frase[i] in vogais:
        print(esp, end= "")
        
    i = i + 1
    
