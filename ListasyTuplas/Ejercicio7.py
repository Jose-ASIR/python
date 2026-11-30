abecedario = list("abcdefghijklmnñopqrstuvwxyz")

for i in range(len(abecedario), 0, -1):
    if i % 3 == 0:
        abecedario.pop(i - 1)

print(abecedario)