import time
import matplotlib.pyplot as plt
import sys

# Aumentando o limite de recursão do Python para testes com n grande.
# O padrão (geralmente 1000) pode ser insuficiente para a análise de desempenho.
sys.setrecursionlimit(10000)

def max_iterativo_com_parciais(A):
    n = len(A)
    if n == 0:
        return None

    x = A[0]
    print(f"  Início: x inicial é {x}")

    for i in range(1, n):
        # Mostra a comparação atual
        print(f"  - Comparando x={x} com A[{i}]={A[i]}", end="")
        if A[i] > x:
            x = A[i]
            print(f" -> Novo máximo encontrado: x agora é {x}")
        else:
            print(" -> x continua sendo o maior.")
    return x


def max_recursivo_com_parciais(A, n):
    if n == 1:
        print(f"  - Caso base (n=1): retornando A[0]={A[0]}")
        return A[0]
    else:
        # Passo recursivo: encontra o máximo dos n-1 primeiros elementos.
        print(f"  Chamada recursiva para encontrar o máximo entre os {n - 1} primeiros elementos.")
        x = max_recursivo_com_parciais(A, n - 1)

        print(f"  - Comparando o máximo parcial x={x} com A[{n - 1}]={A[n - 1]}", end="")
        if x < A[n - 1]:
            print(f" -> Novo máximo encontrado: {A[n - 1]}")
            return A[n - 1]
        else:
            print(f" -> x={x} continua sendo o maior.")
            return x

def max_iterativo(A):
    n = len(A)
    if n == 0: return None
    x = A[0]
    for i in range(1, n):
        if A[i] > x:
            x = A[i]
    return x


def max_recursivo(A, n):
    if n == 1:
        return A[0]
    else:
        x = max_recursivo(A, n - 1)
        if x < A[n - 1]:
            return A[n - 1]
        else:
            return x

def medir_tempo(funcao, A, is_recursivo=False):
    inicio = time.perf_counter()
    if is_recursivo:
        funcao(A, len(A))
    else:
        funcao(A)
    fim = time.perf_counter()
    return (fim - inicio) * 1_000_000  # Retorna em microssegundos (µs)

if __name__ == "__main__":

    print("=" * 65)
    print(" PARTE 1: EXIBIÇÃO DOS RESULTADOS PARCIAIS (n = 10)")
    print("=" * 65)

    vetor_n10 = list(range(1, 11))  # Elementos de 1 a 10

    print("\n[ALGORITMO ITERATIVO - n=10]")
    resultado_iterativo_10 = max_iterativo_com_parciais(vetor_n10)
    print(f"\nResultado final iterativo (n=10): {resultado_iterativo_10}\n")

    print("\n[ALGORITMO RECURSIVO - n=10]")
    resultado_recursivo_10 = max_recursivo_com_parciais(vetor_n10, len(vetor_n10))
    print(f"\nResultado final recursivo (n=10): {resultado_recursivo_10}\n")

    print("\n" + "=" * 65)
    print(" PARTE 2: ANÁLISE DE DESEMPENHO E GRÁFICOS")
    print("=" * 65)

    valores_n = [10, 100, 500, 1000, 2000, 3000, 5000]
    tempos_iterativo = []
    tempos_recursivo = []

    print(f"\nMedindo tempo para diferentes valores de 'n'...\n")
    print(f"{'n':<10} {'Tempo Iterativo (µs)':<25} {'Tempo Recursivo (µs)':<25}")
    print("-" * 65)

    for n in valores_n:
        vetor = list(range(1, n + 1))

        tempo_i = medir_tempo(max_iterativo, vetor, is_recursivo=False)
        tempos_iterativo.append(tempo_i)

        tempo_r = medir_tempo(max_recursivo, vetor, is_recursivo=True)
        tempos_recursivo.append(tempo_r)

        print(f"{n:<10} {tempo_i:<25.4f} {tempo_r:<25.4f}")

    # --- Plotando os gráficos ---
    print("\nGerando gráfico de desempenho...")
    plt.figure(figsize=(10, 6))
    plt.plot(valores_n, tempos_iterativo, 'o-', label='Algoritmo Iterativo', linewidth=2, markersize=8)
    plt.plot(valores_n, tempos_recursivo, 's-', label='Algoritmo Recursivo', linewidth=2, markersize=8)
    plt.xlabel('n (Tamanho do Vetor)')
    plt.ylabel('Tempo de Execução (µs)')
    plt.title('Comparação de Desempenho: Iterativo vs. Recursivo')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)

    plt.show()

    print("\nAnálise completa. Feche a janela do gráfico para finalizar o programa.")