frase = input("Informe a frase desejada:")
i = 0
max = len(frase) 
Fimpar = ""
Fpar = ""

while i < max:
    if i % 2 == 0:
        Fimpar = Fimpar + frase[i]
    i = i + 1

i = 0        
while i < max:
    if i % 2 != 0:
        Fpar = Fpar + frase[i]
    i = i + 1
    
Fint = Fimpar + Fpar
      
print(Fimpar)
print(Fpar)
print(Fint)