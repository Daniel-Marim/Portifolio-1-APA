def soma_recursiva_com_passos(n, A):
    if n == 0:
        print("Soma(0) = 0 (Caso Base)")
        return 0
    else:
        soma_anterior = soma_recursiva_com_passos(n - 1, A)

        elemento_atual = A[n - 1]

        soma_atual = soma_anterior + elemento_atual

        print(f"Soma({n}) = Soma({n - 1}) + A[{n}]  =>  {soma_anterior} + {elemento_atual} = {soma_atual}")

        return soma_atual


def executar_tarefa():

    valores_n = [50, 100]

    for n in valores_n:
        print(f"============== INICIANDO TAREFA PARA n = {n} ==============")

        vetor_A = list(range(1, n + 1))

        print(f"Vetor A criado com {len(vetor_A)} elementos: [1, 2, ..., {n}]")
        print("-" * 50)

        resultado_final = soma_recursiva_com_passos(n, vetor_A)

        print("-" * 50)
        print(f"RESULTADO FINAL PARA n = {n}: {resultado_final}")
        print(f"========================================================\n")

if __name__ == "__main__":
    executar_tarefa()