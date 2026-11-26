nganadores = []

for i in range(6):
    nganador = int(input("Escribe un número ganador: "))
    nganadores.append(nganador)

nganadores.sort()
print(nganadores)