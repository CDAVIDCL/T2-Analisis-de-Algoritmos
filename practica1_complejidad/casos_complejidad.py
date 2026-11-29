# ============================================================
# PRÁCTICA DE CAMPO – SEMANA 2
# PARTE 1: ANÁLISIS MATEMÁTICO DE LA COMPLEJIDAD ALGORÍTMICA
# Curso: Análisis de algoritmos y Estrategias de Programación
# ============================================================

# ------------------------------------------------------------
# CASO 1: Acceso directo a un elemento – O(1)
# ------------------------------------------------------------
productos = [101, 102, 103, 104, 105]

codigo = productos[0]

print("\nCASO 1 - Acceso directo O(1)")
print("Código encontrado:", codigo)


# ------------------------------------------------------------
# CASO 2: Recorrido de una lista – O(n)
# ------------------------------------------------------------
libros = [101, 102, 103, 104, 105]

print("\nCASO 2 - Recorrido de una lista O(n)")
for libro in libros:
    print(libro)


# ------------------------------------------------------------
# CASO 3: Dos ciclos independientes – O(n)
# ------------------------------------------------------------
productos = [10, 20, 30, 40, 50]

print("\nCASO 3 - Dos ciclos independientes O(n)")

for precio in productos:
    print("Precio:", precio)

for precio in productos:
    print("Producto con precio:", precio)


# ------------------------------------------------------------
# CASO 4: Dos ciclos anidados – O(n²)
# ------------------------------------------------------------
productos = [10, 20, 30, 40]

print("\nCASO 4 - Dos ciclos anidados O(n²)")
for i in productos:
    for j in productos:
        print(i, j)


# ------------------------------------------------------------
# CASO 5: Tres ciclos anidados – O(n³)
# ------------------------------------------------------------
datos = [1, 2, 3, 4]

print("\nCASO 5 - Tres ciclos anidados O(n³)")
for i in datos:
    for j in datos:
        for k in datos:
            print(i, j, k)


# ------------------------------------------------------------
# CASO 6: División sucesiva – O(log n)
# ------------------------------------------------------------
n = 1024

print("\nCASO 6 - División sucesiva O(log n)")
while n > 1:
    n = n // 2
    print(n)


# ------------------------------------------------------------
# CASO 7: Ciclo lineal con división sucesiva – O(n log n)
# ------------------------------------------------------------
n = 100

print("\nCASO 7 - Ciclo lineal con división sucesiva O(n log n)")
for i in range(n):
    j = n

    while j > 1:
        j = j // 2


# ------------------------------------------------------------
# CASO 8: Búsqueda lineal con mejor, promedio y peor caso
# ------------------------------------------------------------
numeros = [10, 20, 30, 40, 50]
buscar = 40

print("\nCASO 8 - Búsqueda lineal")
for numero in numeros:
    if numero == buscar:
        print("Número encontrado")
        break


# ------------------------------------------------------------
# CASO 9: Recursividad lineal – O(n)
# ------------------------------------------------------------
def cuenta_regresiva(n):
    if n == 0:
        return

    print(n)
    cuenta_regresiva(n - 1)


print("\nCASO 9 - Recursividad lineal O(n)")
cuenta_regresiva(5)


# ------------------------------------------------------------
# CASO 10: Fibonacci recursivo – O(2^n)
# ------------------------------------------------------------
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


print("\nCASO 10 - Fibonacci recursivo O(2^n)")
print(fibonacci(10))
