import time

def fatorial(n):
    """
    Calcula o fatorial de n utilizando recursão.

    Parâmetro:
    n (int): número inteiro não negativo

    Retorno:
    int: fatorial de n
    """

    if n == 0 or n == 1:
        return 1

    else:
        return n * fatorial(n - 1)


valores = [10, 100, 500, 1000]

for n in valores:

    inicio = time.time()

    resultado = fatorial(n)

    fim = time.time()

    tempo_execucao = fim - inicio

    print(f"n = {n}")
    print(f"Tempo de execução: {tempo_execucao:.6f} segundos")
    print("-" * 40)