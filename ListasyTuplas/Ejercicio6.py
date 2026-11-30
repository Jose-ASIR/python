asignaturas=["Matemáticas","Física","Química","Historia","Lengua"]
suspensas=[]
for asignatura in asignaturas:
    nota=int(input (f"¿Qué nota has sacado en {asignatura}? "))
    if nota<5:
        suspensas.append(asignatura)
    asignaturas=suspensas

print ("\n Tienes que repetir las siguientes asignaturas ")
for asignatura in asignaturas:
    print (f"-{asignatura}")