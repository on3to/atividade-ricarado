# [id, chegada, duracao, prioridade] -> menor número = maior prioridade
processos = [
    ["P1", 2, 6, 4],
    ["P2", 4, 8, 2],
    ["P3", 6, 10, 1],
    ["P4", 8, 12, 3],
]

restante = {p[0]: p[2] for p in processos}
termino = {}
sequencia = []
tempo = 0

while len(termino) < len(processos):
    prontos = [p for p in processos if p[1] <= tempo and restante[p[0]] > 0]
    if not prontos:
        tempo += 1
        continue

    atual = min(prontos, key=lambda p: (p[3], p[1]))
    sequencia.append(atual[0])
    restante[atual[0]] -= 1
    tempo += 1

    if restante[atual[0]] == 0:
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