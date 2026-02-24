num = int(input("Informe um número inteiro: "))

C = (num // 100) % 10
D = (num // 10) % 10
U = num % 10
print(f"Centenas: {C}")
print(f"Dezenas: {D}")
print(f"Unidades: {U}")

soma = C + D + U
print(soma)

if num % 3 == 0:
    print("O número é divisível por 3? Sim")
else:
    print("O número é divisível por 3? Não")
    
if num % 5 == 0:
    print("O número é divisível por 5? Sim")
else:
    print("O número é divisível por 5? Não")
    
if C > 9:
    numc = C % 10
    print(f"Dígito das centenas: {numc}")
elif C < 10 and C > 0:
    print(f"Dígito das centenas: {C}")
    
print(f"Dígito das unidades: {U}")
