import time
import sys

# Aumenta o limite de recursão do Python para permitir n=1000
try:
    sys.setrecursionlimit(1500)
except Exception as e:
    print(f"Aviso: Não foi possível alterar o limite de recursão: {e}")


def f_recursivo(n: int, f0: int) -> int:
    if n == 0:
        return f0
    else:
        return f_recursivo(n - 1, f0) + n + 1

def f_formula(n: int, f0: int) -> int:
    return f0 + (n * (n + 1) // 2) + n

# Função para Medição de Tempo

def medir_tempo(funcao, n: int, f0: int, repeticoes: int = 1000) -> float:
    inicio = time.perf_counter()
    for _ in range(repeticoes):
        funcao(n, f0)
    fim = time.perf_counter()
    # Retorna o tempo médio por execução
    return (fim - inicio) / repeticoes

def analisar_desempenho():
    valores_n = [100, 1000]
    valores_f0 = [1, 10]

    print("Análise de Desempenho: Recorrência vs. Fórmula Fechada")
    print("=" * 75)
    print(f"{'F(0)':<6} | {'n':<7} | {'Implementação':<15} | {'Tempo Médio (µs)':<20} | {'Resultado F(n)':<15}")
    print("-" * 75)

    for f0 in valores_f0:
        for n in valores_n:
            repeticoes_formula = 100000
            tempo_formula_s = medir_tempo(f_formula, n, f0, repeticoes=repeticoes_formula)
            resultado_formula = f_formula(n, f0)
            tempo_formula_us = tempo_formula_s * 1_000_000
            print(f"{f0:<6} | {n:<7} | {'Fórmula':<15} | {tempo_formula_us:<20.4f} | {resultado_formula:<15}")

            repeticoes_rec = 100 if n < 1000 else 10
            tempo_recursivo_s = medir_tempo(f_recursivo, n, f0, repeticoes=repeticoes_rec)
            resultado_recursivo = f_recursivo(n, f0)
            tempo_recursivo_us = tempo_recursivo_s * 1_000_000
            print(f"{f0:<6} | {n:<7} | {'Recursiva':<15} | {tempo_recursivo_us:<20.4f} | {resultado_recursivo:<15}")

            if tempo_formula_s > 0:
                razao = tempo_recursivo_s / tempo_formula_s
                print(f"-> Conclusão para n={n}: A fórmula foi ~{razao:.0f} vezes mais rápida.")
            print("-" * 75)


if __name__ == "__main__":
    analisar_desempenho()