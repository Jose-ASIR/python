asignaturas=["Matemáticas","Física","Química","Historia","Lengua"]
notas=[]
for asignatura in asignaturas:
    nota=int(input(f"¿Qué nota has sacado en {asignatura}? "))
    notas.append(nota)
for i in range(len(asignaturas)):
    print (f"En {asignatura[i]} has sacado {notas[i]}")
