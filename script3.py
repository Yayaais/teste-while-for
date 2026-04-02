n = int(input("Tabuada de: "))
for i in range(101):
    print(f"{n} {chr(215)} {i} = {n * i}")
    if i in range (5, 96, 5):
        continuar = input("Deseja continuar? ")
        if continuar.capitalize() == "Sim":
            continue
        elif continuar.capitalize() == "Não":
            break
        else:
            input("Deu erro, digite novamente (sim/não)")
        