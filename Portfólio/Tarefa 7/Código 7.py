import matplotlib.pyplot as plt
import time


def SOMA_ITERATIVA(A, n):
    soma = 0
    for i in range(n):
        soma = soma + A[i]
    return soma


def SOMA_RECURSIVA(A, n):
    if n == 1:
        return A[0]
    else:
        return A[n - 1] + SOMA_RECURSIVA(A, n - 1)


n_values = range(10, 501, 10)
tempo_iterativa = []
tempo_recursiva = []

for n in n_values:
    A = list(range(1, n + 1))

    start = time.perf_counter()
    for _ in range(100):
        SOMA_ITERATIVA(A, n)
    end = time.perf_counter()
    tempo_iterativa.append((end - start) * 1000)

    start = time.perf_counter()
    for _ in range(100):
        SOMA_RECURSIVA(A, n)
    end = time.perf_counter()
    tempo_recursiva.append((end - start) * 1000)

# Gráfico
plt.figure(figsize=(12, 6))
plt.plot(n_values, tempo_iterativa, 'b-', linewidth=2,
         label='SOMA_ITERATIVA - O(n)', marker='o', markersize=3)
plt.plot(n_values, tempo_recursiva, 'r--', linewidth=2,
         label='SOMA_RECURSIVA - O(n)', marker='s', markersize=3)
plt.xlabel('Tamanho da entrada (n)', fontsize=12)
plt.ylabel('Tempo de execução (ms)', fontsize=12)
plt.title('Comparação: SOMA_ITERATIVA vs SOMA_RECURSIVA',
          fontsize=14, fontweight='bold')
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()