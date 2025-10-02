import time
import matplotlib.pyplot as plt
import numpy as np
import sys

def busca_sequencial_iterativa(A, x, mostrar_parciais=False):
    n = len(A)
    for i in range(n):
        if mostrar_parciais:
            print(f"  [Iterativo] Passo {i + 1}: Comparando x={x} com A[{i}]={A[i]}")
        if A[i] == x:
            if mostrar_parciais:
                print(f"  -> Encontrado!")
            return True

    if mostrar_parciais:
        print(f"  -> Elemento não encontrado após {n} passos.")
    return False

def busca_sequencial_recursiva(A, x, mostrar_parciais=False):
    def _recursiva(indice_atual):
        if indice_atual >= len(A):
            if mostrar_parciais:
                print(f"  -> Elemento não encontrado.")
            return False

        if mostrar_parciais:
            print(f"  [Recursivo] Passo {indice_atual + 1}: Comparando x={x} com A[{indice_atual}]={A[indice_atual]}")

        if A[indice_atual] == x:
            if mostrar_parciais:
                print(f"  -> Encontrado!")
            return True

        return _recursiva(indice_atual + 1)

    return _recursiva(0)

def main():
    print("=" * 60)
    print("PARTE 1: EXIBIÇÃO DOS RESULTADOS PARCIAIS")
    print("=" * 60)

    n_parcial = 10
    A_parcial = list(range(1, n_parcial + 1))
    x_buscar = 7

    print(f"\nVetor A = {A_parcial}")
    print(f"Buscando pelo elemento x = {x_buscar}\n")

    print("--- Executando Algoritmo Iterativo ---")
    resultado_i = busca_sequencial_iterativa(A_parcial, x_buscar, mostrar_parciais=True)
    print(f"Resultado final: {'SIM' if resultado_i else 'NÃO'}\n")

    print("--- Executando Algoritmo Recursivo ---")
    resultado_r = busca_sequencial_recursiva(A_parcial, x_buscar, mostrar_parciais=True)
    print(f"Resultado final: {'SIM' if resultado_r else 'NÃO'}\n")

    # --- Parte 2: Apresentar e analisar os gráficos de tempo ---
    print("\n" + "=" * 60)
    print("PARTE 2: ANÁLISE DE DESEMPENHO E GRÁFICOS")
    print("=" * 60)
    print("\nMedindo o tempo de execução para o pior caso (elemento não encontrado)...")

    valores_n = [10, 100, 500, 1000, 2000, 3000, 4000]

    sys.setrecursionlimit(max(valores_n) + 100)

    tempos_i = []
    tempos_r = []

    for n in valores_n:
        A = list(range(1, n + 1))
        x_pior_caso = 0

        inicio = time.perf_counter()
        busca_sequencial_iterativa(A, x_pior_caso)
        fim = time.perf_counter()
        tempos_i.append((fim - inicio) * 1e6)

        inicio = time.perf_counter()
        busca_sequencial_recursiva(A, x_pior_caso)
        fim = time.perf_counter()
        tempos_r.append((fim - inicio) * 1e6)

    print("\n" + "-" * 55)
    print(f"{'n':<10} | {'Tempo Iterativo (µs)':<20} | {'Tempo Recursivo (µs)':<20}")
    print("-" * 55)
    for i, n in enumerate(valores_n):
        print(f"{n:<10} | {tempos_i[i]:<20.4f} | {tempos_r[i]:<20.4f}")
    print("-" * 55)

    plt.style.use('seaborn-v0_8-whitegrid')
    plt.figure(figsize=(10, 6))
    plt.plot(valores_n, tempos_i, 'o-', label='Busca Iterativa', linewidth=2, markersize=8)
    plt.plot(valores_n, tempos_r, 's--', label='Busca Recursiva', linewidth=2, markersize=8)

    plt.title('Desempenho da Busca Sequencial (Pior Caso)')
    plt.xlabel('Tamanho do Vetor (n)')
    plt.ylabel('Tempo de Execução (microssegundos µs)')
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    main()