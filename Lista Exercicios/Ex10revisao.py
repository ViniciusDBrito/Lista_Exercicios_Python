strg1 = input("Informe uma palavra: ")
strg2 = input("Informe outra palavra: ")

max1 = len(strg1)
max2 = len(strg2)
i = 0

if strg1 == "":
    print(strg2)
if strg2 == "":
    print(strg1)

elif (max1 > max2) and (strg2 != "") and (strg1 != ""):
    while i < max2:
        print(strg1[i], end="")
        print(strg2[i], end="")
        
        i = i + 1
        
    while i < max1:
        print(strg1[i], end="")
        
        i = i + 1
        
        
elif (max2 > max1) and (strg2 != "") and (strg1 != ""):
    while i < max1:
        print(strg1[i], end="")
        print(strg2[i], end="")
        
        i = i + 1
        
    while i < max2:
        print(strg2[i], end="")
        
        i = i + 1