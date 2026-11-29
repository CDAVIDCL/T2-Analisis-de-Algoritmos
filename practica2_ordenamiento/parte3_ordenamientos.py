import random
import sys

def intercambio(datos):
  """Compara cada posicion con todas las posiciones posteriores."""
  n = len(datos)
  for i in range(n - 1):
      for j in range(i + 1, n):
         if datos[i] > datos[j]:
             datos[i], datos[j] = datos[j], datos[i]
  return datos

def burbuja(datos):
  """Intercambia vecinos y termina si una pasada no produce cambios."""
  for fin in range(len(datos) - 1, 0, -1):
     hubo_cambio = False
     for j in range(fin):
         if datos[j] > datos[j + 1]:
             datos[j], datos[j + 1] = datos[j + 1], datos[j]
             hubo_cambio = True
     if not hubo_cambio:
         break
  return datos

def insercion(datos):
  """Inserta cada valor en el prefijo que ya esta ordenado."""
  for i in range(1, len(datos)):
      actual = datos[i]
      j=i-1
      while j >= 0 and datos[j] > actual:
         datos[j + 1] = datos[j]
         j -= 1
      datos[j + 1] = actual
  return datos

def seleccion(datos):
  """Busca el minimo restante y lo coloca en su posicion definitiva."""
  n = len(datos)
  for i in range(n - 1):
     minimo = i
     for j in range(i + 1, n):
         if datos[j] < datos[minimo]:
             minimo = j
     if minimo != i:
         datos[i], datos[minimo] = datos[minimo], datos[i]
  return datos

def quicksort(datos):
  """Particion de Hoare con el valor central como pivote."""
  def ordenar(izquierda, derecha):
     i, j = izquierda, derecha
     pivote = datos[(izquierda + derecha) // 2]

     while i <= j:
         while datos[i] < pivote:
             i += 1
         while datos[j] > pivote:
             j -= 1
         if i <= j:
             datos[i], datos[j] = datos[j], datos[i]
             i += 1
             j -= 1
     if izquierda < j:
         ordenar(izquierda, j)
     if i < derecha:
         ordenar(i, derecha)

  if len(datos) > 1:
      ordenar(0, len(datos) - 1)
  return datos

def mergesort(datos):
  """Divide intervalos y fusiona usando un arreglo auxiliar compartido."""
  auxiliar = [0] * len(datos)

  def ordenar(inicio, fin):
    if fin - inicio <= 1:
        return
    medio = (inicio + fin) // 2
    ordenar(inicio, medio)
    ordenar(medio, fin)
    i, j, k = inicio, medio, inicio
    while i < medio and j < fin:
        if datos[i] <= datos[j]:
            auxiliar[k] = datos[i]
            i += 1
        else:
            auxiliar[k] = datos[j]
            j += 1
        k += 1
    while i < medio:
        auxiliar[k] = datos[i]
        i += 1
        k += 1
    while j < fin:
        auxiliar[k] = datos[j]
        j += 1
        k += 1
    for k in range(inicio, fin):
        datos[k] = auxiliar[k]

  ordenar(0, len(datos))
  return datos

def heapsort(datos):
  """Construye un max-heap y extrae el mayor hacia el final."""
  n = len(datos)

  def ajustar(raiz, limite):
    # El limite es exclusivo; este ajuste no utiliza recursion.
    while 2 * raiz + 1 < limite:
       hijo = 2 * raiz + 1
       if hijo + 1 < limite and datos[hijo + 1] > datos[hijo]:
           hijo += 1
       if datos[raiz] >= datos[hijo]:
           break
       datos[raiz], datos[hijo] = datos[hijo], datos[raiz]
       raiz = hijo

  for raiz in range(n // 2 - 1, -1, -1):
     ajustar(raiz, n)
  for fin in range(n - 1, 0, -1):
     datos[0], datos[fin] = datos[fin], datos[0]
     ajustar(0, fin)
  return datos

ALGORITMOS = {
  "1": ("Intercambio", intercambio),
  "2": ("Burbuja", burbuja),
  "3": ("Insercion", insercion),
  "4": ("Seleccion", seleccion),
  "5": ("Quicksort", quicksort),
  "6": ("Mergesort", mergesort),
  "7": ("Heapsort", heapsort),
}

def generar_conjuntos(n, semilla=2026):
  """Genera los cuatro escenarios sin ordenar con funciones integradas."""
  if n < 0:
      raise ValueError("El tamano no puede ser negativo.")
  azar = random.Random(semilla)
  # El arreglo ascendente se construye directamente y se recorre al reves.
  ascendente = list(range(1, n + 1))
  return {
      "Aleatorio": [azar.randint(1, max(1, n * 10)) for _ in range(n)],
      "Ascendente": ascendente,
      "Descendente": ascendente[::-1],
      # Con n >= 2 hay como maximo n//2 valores distintos: hay repetidos.
      "Repetidos": [azar.randint(1, max(1, n // 2)) for _ in range(n)],
  }

def frecuencias(datos):
  """Cuenta las apariciones para comprobar que no se pierdan valores."""
  conteo = {}
  for valor in datos:
      conteo[valor] = conteo.get(valor, 0) + 1
  return conteo

def verificar(original, resultado):
  """Exige orden ascendente, igual cantidad e iguales multiplicidades."""
  if len(original) != len(resultado):
      return False
  for i in range(len(resultado) - 1):

     if resultado[i] > resultado[i + 1]:
         return False
  return frecuencias(original) == frecuencias(resultado)

def ejecutar(opcion, base):
  """Todos reciben copias de la misma base, que nunca se modifica."""
  opciones = ALGORITMOS if opcion == "8" else {opcion: ALGORITMOS[opcion]}
  resultados = []
  for nombre, algoritmo in opciones.values():
      resultado = algoritmo(base.copy())
      correcto = verificar(base, resultado)
      print(f"{nombre:<12} -> {resultado}")
      print("Verificacion:", "CORRECTO" if correcto else "ERROR")
      resultados.append((nombre, resultado, correcto))
  coinciden = all(r[1] == resultados[0][1] for r in resultados)
  if len(resultados) > 1:
      print("Todos coinciden:", "SI" if coinciden else "NO")
  print("Base conservada:", base)
  return resultados

def leer_entero(mensaje, minimo=1):
  while True:
      try:
         valor = int(input(mensaje))
         if valor >= minimo:
             return valor
      except ValueError:
         pass
      print(f"Ingrese un numero entero mayor o igual que {minimo}.")

def elegir_datos():
  tipos = ("Aleatorio", "Ascendente", "Descendente", "Repetidos")
  print("\nCONJUNTOS DE DATOS")
  for i, nombre in enumerate(tipos, 1):
      print(f"{i}. {nombre}")
  print("5. Ingresar enteros manualmente")
  while True:
      opcion = input("Seleccione el tipo: ").strip()
      if opcion in ("1", "2", "3", "4", "5"):
          break
      print("Opcion invalida.")
  if opcion == "5":
      while True:
          try:
             base = [int(x) for x in input("Enteros separados por espacios: ").split()]
             if base:
                 return "Manual", base
          except ValueError:
             pass
          print("Ingrese al menos un entero; no utilice letras.")
  n = leer_entero("Cantidad de datos: ")
  semilla = leer_entero("Semilla (por ejemplo 2026): ", 0)
  tipo = tipos[int(opcion) - 1]
  return tipo, generar_conjuntos(n, semilla)[tipo]

def menu():
  print("PARTE 3 - ALGORITMOS DE ORDENAMIENTO")
  tipo, base = elegir_datos()
  while True:
     print(f"\nDatos activos ({tipo}, n={len(base)}): {base}")
     for clave, (nombre, _) in ALGORITMOS.items():
         print(f"{clave}. {nombre}")
     print("8. Ejecutar todos con la misma base")
     print("9. Cambiar el conjunto de datos")
     print("0. Salir")
     opcion = input("Seleccione una opcion: ").strip()
     if opcion == "0":
         print("Programa finalizado.")
         break
     if opcion == "9":
         tipo, base = elegir_datos()
     elif opcion in ALGORITMOS or opcion == "8":
         ejecutar(opcion, base)
     else:
         print("Opcion invalida. Elija entre 0 y 9.")

def demostracion():
  """Ejecuta los 7 metodos con cada uno de los 4 escenarios."""
  print("DEMOSTRACION REPRODUCIBLE - n=10 - semilla=2026")
  for tipo, base in generar_conjuntos(10, 2026).items():
     print(f"\nESCENARIO: {tipo}")
     print("Entrada:", base)
     ejecutar("8", base)

if __name__ == "__main__":
    try:
       if "--demo" in sys.argv[1:]:
           demostracion()
       else:
           menu()
    except (EOFError, KeyboardInterrupt):
       print("\nPrograma finalizado.")
