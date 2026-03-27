import math

# Função recursiva
def F_recursivo(n):
    if n == 1:
        return 2
    return 2 * F_recursivo(n - 1) + n**2


# Fórmula fechada (usando math)
def F_formula(n):
    # Fórmula fechada derivada da recorrência:
    # F(n) = 3 * 2^n - (n^2 + 2n + 2)
    return 3 * (2 ** n) - (n**2 + 2*n + 2)


# Programa principal
n = int(input("Digite o valor de n (pequeno, ex: até 20): "))

if n < 1:
    print("n deve ser maior ou igual a 1.")
else:
    resultado_rec = F_recursivo(n)
    resultado_form = F_formula(n)

    print(f"\nResultado (Recursivo): F({n}) = {resultado_rec}")
    print(f"Resultado (Fórmula fechada): F({n}) = {resultado_form}")