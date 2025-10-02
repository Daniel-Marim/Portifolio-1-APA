import time
import matplotlib.pyplot as plt


def soma_quadrados_a(n):
    x = 0
    for j in range(1, n + 1):
        x = x + j * j
    return x

def soma_quadrados_b(n):
    x = (n * (n + 1) * (2 * n + 1)) // 6
    return x

def medir_tempo(funcao, n, repeticoes=1000):
    inicio = time.perf_counter()
    for _ in range(repeticoes):
        funcao(n)
    fim = time.perf_counter()
    return (fim - inicio) / repeticoes

def comparar_algoritmos():
    valores_n = [10, 50, 100, 500, 1000, 5000, 10000]
    tempos_a = []
    tempos_b = []


    print(f"{'n':<10} {'Resultado (x)':<15} {'Tempo A (µs)':<20} {'Tempo B (µs)':<20} {'Razão A/B':<15}")
    print("-" * 85)

    for n in valores_n:
        resultado_x = soma_quadrados_b(n)

        tempo_a = medir_tempo(soma_quadrados_a, n, repeticoes=1000) * 1_000_000
        tempo_b = medir_tempo(soma_quadrados_b, n, repeticoes=1000) * 1_000_000

        tempos_a.append(tempo_a)
        tempos_b.append(tempo_b)

        razao = tempo_a / tempo_b if tempo_b > 0 else 0

        print(f"{n:<10} {resultado_x:<15} {tempo_a:<20.4f} {tempo_b:<20.4f} {razao:<15.2f}x")

    #GRAFICO
    
    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.plot(valores_n, tempos_a, 'o-', label='Algoritmo A (Loop)', linewidth=2, markersize=8)
    plt.plot(valores_n, tempos_b, 's-', label='Algoritmo B (Fórmula)', linewidth=2, markersize=8)
    plt.xlabel('n (valor de entrada)')
    plt.ylabel('Tempo de execução (µs)')
    plt.title('Tempo de Execução x n')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.subplot(1, 2, 2)
    razoes = [ta / tb for ta, tb in zip(tempos_a, tempos_b)]
    plt.plot(valores_n, razoes, 'D-', color='red', linewidth=2, markersize=8)
    plt.xlabel('n (valor de entrada)')
    plt.ylabel('Razão (Tempo A / Tempo B)')
    plt.title('Eficiência Relativa')
    plt.grid(True, alpha=0.3)
    plt.axhline(y=1, color='gray', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    comparar_algoritmos()