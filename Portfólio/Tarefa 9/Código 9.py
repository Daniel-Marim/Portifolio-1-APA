def _soma_dir_esq_helper(k, n, A, partial_results):
    if k > n:
        return 0

    soma_do_resto = _soma_dir_esq_helper(k + 1, n, A, partial_results)
    resultado_atual = A[k - 1] + soma_do_resto
    partial_results.append(resultado_atual)

    return resultado_atual


def soma_dir_esq(A):
    partial_results = []
    n = len(A)
    _soma_dir_esq_helper(1, n, A, partial_results)
    return partial_results


def _soma_esq_dir_helper(i, A, partial_results):
    if i <= 0:
        return 0

    soma_anterior = _soma_esq_dir_helper(i - 1, A, partial_results)

    resultado_atual = soma_anterior + A[i - 1]
    partial_results.append(resultado_atual)

    return resultado_atual


def soma_esq_dir(A):
    partial_results = []
    n = len(A)
    _soma_esq_dir_helper(n, A, partial_results)
    return partial_results


def executar_tarefa9():
    for n in [50, 100]:
        print(f"\n{'=' * 25} ANÁLISE PARA N = {n} {'=' * 25}")

        A = list(range(1, n + 1))

        resultados_sde = soma_dir_esq(A)
        resultados_sed = soma_esq_dir(A)

        print(f"{'Passo':<10} | {'Soma-Dir-Esq (parcial)':<25} | {'Soma-Esq-Dir (parcial)':<25}")
        print("-" * 70)

        for i in range(n):
            passo = i + 1
            # Para SDE, a lista é gerada do fim para o começo, então a invertemos para exibição
            val_sde = resultados_sde[i]
            val_sed = resultados_sed[i]
            print(f"{passo:<10} | {val_sde:<25} | {val_sed:<25}")

        soma_total_calculada = n * (n + 1) // 2
        print("-" * 70)
        print(f"SOMA TOTAL (Verificação com a fórmula n*(n+1)/2): {soma_total_calculada}")
        print(f"Resultado Final Soma-Dir-Esq: {resultados_sde[-1]}")
        print(f"Resultado Final Soma-Esq-Dir: {resultados_sed[-1]}\n")

executar_tarefa9()