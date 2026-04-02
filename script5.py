x = [1, 2, 3, 4]
x.append(99)
print(x)



#--------------- adicione um elemento: 8 [8]     adicione um elemento: 9  [8,9]....
x = []
while True:
    n = input("Adicione um número: ")
    if n.lower() == "parar":
        break
    else:
        x.append(int(n))
        print(x)


#---------- elemento elevado ao quadrado

x= [1, 2, 3, 4]
y = []
for i in x:
    y.append(i**2)
print(y)

y = [i**2 for i in x]
print(y)




#------------métodos
x= [1, 2, 3]
x[0] = 99
print(x)


#---------------------

dados = 