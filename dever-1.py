import random
import time

# Implementação do Insertion Sort
def insertion_sort(lista):
    for i in range(1, len(lista)):
        chave = lista[i]
        j = i - 1

        while j >= 0 and lista[j] > chave:
            lista[j + 1] = lista[j]
            j -= 1

        lista[j + 1] = chave

    return lista


# Tamanhos das listas
tamanhos = [1000, 5000, 10000, 20000, 50000]

print("\nComparação de Algoritmos de Ordenação\n")

for n in tamanhos:

    # Gerar lista aleatória
    lista = [random.randint(0, 100000) for _ in range(n)]

    # Criar cópia para o segundo algoritmo
    lista_copia = lista.copy()

    # Medir tempo do Insertion Sort
    inicio = time.time()
    insertion_sort(lista)
    fim = time.time()
    tempo_insertion = fim - inicio

    # Medir tempo do sorted()
    inicio = time.time()
    sorted(lista_copia)
    fim = time.time()
    tempo_sorted = fim - inicio

    # Mostrar resultados
    print(f"Tamanho da lista: {n}")
    print(f"Insertion Sort: {tempo_insertion:.6f} segundos")
    print(f"sorted() (Timsort): {tempo_sorted:.6f} segundos")
    print("-" * 40)