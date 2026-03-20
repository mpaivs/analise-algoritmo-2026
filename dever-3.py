def eh_palindromo(array, inicio=0, fim=None):
    if fim is None:
        fim = len(array) - 1

    # Caso base: se os índices se cruzarem ou forem iguais
    if inicio >= fim:
        return True

    # Se os elementos forem diferentes, não é palíndromo
    if array[inicio] != array[fim]:
        return False

    # Chamada recursiva avançando para o centro
    return eh_palindromo(array, inicio + 1, fim - 1)


# Testes
array1 = [0, 1, 2, 3, 2, 1, 0]
array2 = ["a", "b", "b", "a"]
array3 = ["a", "b", "c", "b", "a"]
array4 = ["a", "b", "c", "f", "b", "a"]

print(eh_palindromo(array1))  # True
print(eh_palindromo(array2))  # True
print(eh_palindromo(array3))  # True
print(eh_palindromo(array4))  # False