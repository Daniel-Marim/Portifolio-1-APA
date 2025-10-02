import time
import matplotlib.pyplot as plt

def lista_primo(n):
    if n < 2:
        return []

    primo = [True] * (n + 1)
    primo[0] = primo[1] = False

    for i in range(2, int(n ** 0.5) + 1):
        if primo[i]:
            for j in range(i * i, n + 1, i):
                primo[j] = False

    return [i for i in range(2, n + 1) if primo[i]]

def medir_tempo(n):
    inicio = time.time()
    primos = lista_primo(n)
    fim = time.time()
    return fim - inicio, len(primos)


valores = [100, 500, 1000, 5000, 10000, 50000]
print("Tabela de Performance - Números Primos")
print("-" * 45)
print(f"{'n':<8} {'Tempo (s)':<12} {'Qtd Primos':<12}")
print("-" * 45)

tempos = []
for n in valores:
    tempo, qtd = medir_tempo(n)
    print(f"{n:<8} {tempo:<12.6f} {qtd:<12}")
    tempos.append(tempo)

plt.figure(figsize=(10, 6))
plt.plot(valores, tempos, 'o-', linewidth=2)
plt.xlabel('n')
plt.ylabel('Tempo de Execução (segundos)')
plt.title('Performance: Tempo vs n')
plt.grid(True)
plt.show()

print(f"\nExemplo: Primos <= 20: {lista_primo(20)}")