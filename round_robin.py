# [id, chegada, duracao]
processos = [
    ["P1", 2, 6],
    ["P2", 4, 8],
    ["P3", 6, 10],
    ["P4", 8, 12],
]
quantum = 2

ordenados = sorted(processos, key=lambda p: p[1])
restante = {p[0]: p[2] for p in processos}
termino = {}
fila = []
sequencia = []
tempo = 0
i = 0

while len(termino) < len(processos):
    while i < len(ordenados) and ordenados[i][1] <= tempo:
        fila.append(ordenados[i])
        i += 1

    if not fila:
        tempo += 1
        continue

    atual = fila.pop(0)
    fatia = min(quantum, restante[atual[0]])
    tempo += fatia
    restante[atual[0]] -= fatia
    sequencia.append(f"{atual[0]}({fatia})")

    while i < len(ordenados) and ordenados[i][1] <= tempo:
        fila.append(ordenados[i])
        i += 1

    if restante[atual[0]] > 0:
        fila.append(atual)
    else:
        termino[atual[0]] = tempo

vida = [termino[p[0]] - p[1] for p in processos]
espera = [vida[i] - processos[i][2] for i in range(len(processos))]

# tempo de vida e de espera de cada processo
for i in range(len(processos)):
    print(f"{processos[i][0]}: vida = {vida[i]}, espera = {espera[i]}")
print()

print(f"Tempo médio de vida: {sum(vida) / len(processos):.2f}")
print(f"Tempo médio de espera: {sum(espera) / len(processos):.2f}")
print("Sequência:", " -> ".join(sequencia))