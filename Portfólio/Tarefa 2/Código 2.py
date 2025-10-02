import itertools
import time
from math import factorial
from tqdm import tqdm


def gerar_rotas(cidades, mostrar_rotas=False):
    cidade_inicial = cidades[0]
    outras_cidades = cidades[1:]

    total_permutacoes = factorial(len(outras_cidades))

    rotas = []
    contador = 0

    print(f"\nProcessando {len(cidades)} cidades...")
    print(f"Cidade inicial fixada: {cidade_inicial}")
    print(f"Total de rotas a processar: {total_permutacoes:,}")
    print("-" * 50)

    permutacoes = itertools.permutations(outras_cidades)

    for permutacao in tqdm(permutacoes, total=total_permutacoes,
                           desc="Processando rotas",
                           bar_format='{l_bar}{bar}| {n_fmt}/{total_fmt} [{elapsed}<{remaining}, {rate_fmt}]'):
        contador += 1
        rota_completa = [cidade_inicial] + list(permutacao) + [cidade_inicial]
        rotas.append(rota_completa)

        if mostrar_rotas:
            rota_str = " -> ".join(map(str, rota_completa))
            print(f"Rota {contador:3d}: {rota_str}")


    return rotas


def main():
    print("SIMULADOR DO CAIXEIRO VIAJANTE")
    print("Testando performance com diferentes números de cidades")
    print("=" * 55)

    try:
        while True:
            try:
                n = int(input("Número de cidades (mínimo 3, recomendado <= 10): "))
                if n >= 3:
                    break
                else:
                    print("Digite um número >= 3")
            except ValueError:
                print("Digite um número válido")

        num_rotas_teorico = factorial(n - 1)
        if n > 10:
            print(f"\nAVISO: {n} cidades = {num_rotas_teorico:,} rotas!")
            continuar = input("Isso pode demorar muito. Continuar? (s/n): ")
            if continuar.lower() != 's':
                print("Cancelado.")
                return

        mostrar = input("\nMostrar cada rota sendo processada? (s/n): ").lower() == 's'

        cidades = list(range(1, n + 1))

        print(f"\nIniciando processamento de {n} cidades...")
        print(f"Rotas esperadas: ({n}-1)! = {num_rotas_teorico:,}")

        # Cronometragem da execução real
        inicio = time.time()
        rotas = gerar_rotas(cidades, mostrar)
        fim = time.time()

        tempo_total = fim - inicio

        print(f"\n{'=' * 50}")
        print("RESULTADOS:")
        print(f"Cidades processadas: {n}")
        print(f"Total de rotas encontradas: {len(rotas):,}")
        print(f"Tempo total de execução: {tempo_total:.3f} segundos")

        if tempo_total > 0:
            rotas_por_segundo = len(rotas) / tempo_total
            print(f"Velocidade: {rotas_por_segundo:,.0f} rotas/segundo")

        if not mostrar and len(rotas) > 0:
            print(f"\nPrimeiras 5 rotas encontradas:")
            for i in range(min(5, len(rotas))):
                rota_str = " -> ".join(map(str, rotas[i]))
                print(f"  {i + 1}: {rota_str}")

        print(f"\n{'=' * 50}")
        print("TABELA DE COMPARAÇÃO:")
        print(f"{'n':>3} | {'Rotas':>8} | {'Tempo Estimado':>15}")
        print("-" * 35)

        for i in range(3, min(n + 3, 13)):
            rotas_i = factorial(i - 1)

            if i == n:
                tempo_est = f"{tempo_total:.3f}s"
                atual = " <-- ATUAL"
            elif i < n:
                if tempo_total > 0:
                    fator = rotas_i / len(rotas)
                    tempo_est_val = tempo_total * fator
                    if tempo_est_val < 0.001:
                        tempo_est = "< 0.001s"
                    else:
                        tempo_est = f"{tempo_est_val:.3f}s"
                else:
                    tempo_est = "< 0.001s"
                atual = ""
            else:
                if tempo_total > 0 and len(rotas) > 0:
                    fator = rotas_i / len(rotas)
                    tempo_est_val = tempo_total * fator
                    if tempo_est_val < 60:
                        tempo_est = f"{tempo_est_val:.1f}s"
                    elif tempo_est_val < 3600:
                        tempo_est = f"{tempo_est_val / 60:.1f}min"
                    else:
                        tempo_est = f"{tempo_est_val / 3600:.1f}h"
                else:
                    tempo_est = "?"
                atual = ""

            print(f"{i:3d} | {rotas_i:8,} | {tempo_est:>15}{atual}")

        print(f"{'=' * 50}")

    except KeyboardInterrupt:
        print("\n\nProcessamento interrompido pelo usuário.")
    except ImportError:
        print("\nERRO: Biblioteca 'tqdm' não encontrada.")
        print("Instale com: pip install tqdm")


if __name__ == "__main__":
    main()