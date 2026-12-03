palabra=input("Escribe una palabra ").lower()
for vocal in "aeiou":
    cantidad=vocal.count(vocal)
    print (f"{vocal}: {cantidad}")
