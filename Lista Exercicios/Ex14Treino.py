A = float(input("Insira um valor para a incognita A: "))
B = float(input("Insira um valor para a incognita B: "))
C = float(input("Insira um valor para a incognita C: "))

delta = ((B ** 2) - (4 * A * C))

if (delta < 0):
    print("Não existem raizes reais! (delta é menor que 0)")
elif (delta == 0):
    x1 = (-B) / 2*A
    print(f"Delta igual a zero! Raiz: {x1}")
else:
    x1 = ((-B) + (delta ** 0.5)) / 2* A
    x2 = ((-B) - (delta ** 0.5)) / 2* A
    print(f"Os valores para as raizes são: {x1} e {x2}")
