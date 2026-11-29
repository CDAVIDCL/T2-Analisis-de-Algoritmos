
import tkinter as tk
from tkinter import ttk, messagebox
import math
import time


class FloydApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Algoritmo de Floyd - Programación Dinámica")
        self.root.geometry("1150x800")
        self.root.configure(bg="#f0f4f8")

        self.ciudades = [
            "Lima",
            "Ica",
            "Ayacucho",
            "Abancay",
            "Cusco"
        ]

        self.posiciones = {
            "Lima": (90, 60),
            "Ica": (90, 230),
            "Ayacucho": (280, 140),
            "Abancay": (460, 230),
            "Cusco": (620, 60)
        }

        self.conexiones = {}
        self.distancias = None
        self.siguiente = None

        self.crear_interfaz()
        self.cargar_ejemplo()

    def crear_interfaz(self):

        tk.Label(
            self.root,
            text="ALGORITMO DE FLOYD-WARSHALL",
            font=("Arial", 23, "bold"),
            bg="#f0f4f8"
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Programación dinámica - Rutas mínimas",
            font=("Arial", 12),
            bg="#f0f4f8"
        ).pack()

        # Formulario de conexiones
        formulario = tk.Frame(
            self.root,
            bg="#f0f4f8"
        )
        formulario.pack(pady=10)

        tk.Label(
            formulario,
            text="Origen:",
            bg="#f0f4f8"
        ).grid(row=0, column=0, padx=5)

        self.origen = ttk.Combobox(
            formulario,
            values=self.ciudades,
            state="readonly",
            width=12
        )
        self.origen.grid(row=0, column=1)
        self.origen.set("Lima")

        tk.Label(
            formulario,
            text="Destino:",
            bg="#f0f4f8"
        ).grid(row=0, column=2, padx=5)

        self.destino = ttk.Combobox(
            formulario,
            values=self.ciudades,
            state="readonly",
            width=12
        )
        self.destino.grid(row=0, column=3)
        self.destino.set("Cusco")

        tk.Label(
            formulario,
            text="Distancia:",
            bg="#f0f4f8"
        ).grid(row=0, column=4, padx=5)

        self.entry_distancia = ttk.Entry(
            formulario,
            width=8
        )
        self.entry_distancia.grid(row=0, column=5)

        ttk.Button(
            formulario,
            text="Agregar / modificar",
            command=self.agregar_conexion
        ).grid(row=0, column=6, padx=5)

        ttk.Button(
            formulario,
            text="Eliminar conexión",
            command=self.eliminar_conexion
        ).grid(row=0, column=7, padx=5)

        ttk.Button(
            formulario,
            text="Cargar ejemplo",
            command=self.cargar_ejemplo
        ).grid(row=0, column=8, padx=5)

        # Representación gráfica
        self.canvas = tk.Canvas(
            self.root,
            width=720,
            height=280,
            bg="white",
            highlightthickness=1
        )

        self.canvas.pack(pady=5)

        # Matrices
        frame_matrices = tk.Frame(
            self.root,
            bg="#f0f4f8"
        )
        frame_matrices.pack(pady=5)

        frame_inicial = tk.LabelFrame(
            frame_matrices,
            text="MATRIZ DE DISTANCIAS INICIALES",
            font=("Arial", 10, "bold"),
            bg="#f0f4f8"
        )
        frame_inicial.grid(
            row=0, column=0, padx=10
        )

        frame_final = tk.LabelFrame(
            frame_matrices,
            text="MATRIZ DE DISTANCIAS MÍNIMAS",
            font=("Arial", 10, "bold"),
            bg="#f0f4f8"
        )
        frame_final.grid(
            row=0, column=1, padx=10
        )

        self.tabla_inicial = self.crear_tabla(
            frame_inicial
        )

        self.tabla_final = self.crear_tabla(
            frame_final
        )

        ttk.Button(
            self.root,
            text="EJECUTAR ALGORITMO DE FLOYD",
            command=self.ejecutar_floyd
        ).pack(pady=10)

        # Consulta de rutas
        consulta = tk.Frame(
            self.root,
            bg="#f0f4f8"
        )

        consulta.pack(pady=5)

        tk.Label(
            consulta,
            text="Consultar ruta:",
            font=("Arial", 11, "bold"),
            bg="#f0f4f8"
        ).grid(row=0, column=0, padx=5)

        self.consulta_origen = ttk.Combobox(
            consulta,
            values=self.ciudades,
            state="readonly",
            width=12
        )

        self.consulta_origen.grid(
            row=0, column=1, padx=5
        )
        self.consulta_origen.set("Lima")

        self.consulta_destino = ttk.Combobox(
            consulta,
            values=self.ciudades,
            state="readonly",
            width=12
        )

        self.consulta_destino.grid(
            row=0, column=2, padx=5
        )
        self.consulta_destino.set("Cusco")

        ttk.Button(
            consulta,
            text="Buscar ruta mínima",
            command=self.consultar_ruta
        ).grid(row=0, column=3, padx=10)

        self.lbl_ruta = tk.Label(
            self.root,
            text="Ruta encontrada: -",
            font=("Arial", 12, "bold"),
            fg="#2980b9",
            bg="#f0f4f8"
        )
        self.lbl_ruta.pack(pady=3)

        self.lbl_distancia = tk.Label(
            self.root,
            text="Distancia mínima: -",
            font=("Arial", 14, "bold"),
            fg="#27ae60",
            bg="#f0f4f8"
        )
        self.lbl_distancia.pack(pady=3)

        self.lbl_operaciones = tk.Label(
            self.root,
            text="Comparaciones: 0 | Actualizaciones: 0",
            font=("Arial", 11),
            bg="#f0f4f8"
        )
        self.lbl_operaciones.pack(pady=2)

        self.lbl_tiempo = tk.Label(
            self.root,
            text="Tiempo de cálculo: 0 s",
            font=("Arial", 11),
            bg="#f0f4f8"
        )
        self.lbl_tiempo.pack(pady=2)

        self.lbl_estado = tk.Label(
            self.root,
            text="Estado: listo para ejecutar",
            font=("Arial", 12, "bold"),
            fg="#2980b9",
            bg="#f0f4f8"
        )
        self.lbl_estado.pack(pady=3)

    def crear_tabla(self, contenedor):

        columnas = ["Ciudad"] + self.ciudades

        tabla = ttk.Treeview(
            contenedor,
            columns=columnas,
            show="headings",
            height=5
        )

        for columna in columnas:

            tabla.heading(
                columna,
                text=columna
            )

            tabla.column(
                columna,
                width=83 if columna == "Ciudad" else 75,
                anchor="center"
            )

        tabla.pack(padx=5, pady=5)

        return tabla

    def clave_conexion(self, origen, destino):

        return tuple(sorted((origen, destino)))

    def cargar_ejemplo(self):

        # Distancias ficticias para fines académicos
        datos = [
            ("Lima", "Ica", 300),
            ("Lima", "Ayacucho", 550),
            ("Lima", "Cusco", 1200),
            ("Ica", "Ayacucho", 350),
            ("Ica", "Abancay", 750),
            ("Ayacucho", "Abancay", 400),
            ("Ayacucho", "Cusco", 700),
            ("Abancay", "Cusco", 200)
        ]

        self.conexiones = {
            self.clave_conexion(a, b): d
            for a, b, d in datos
        }

        self.reiniciar_resultados()

    def agregar_conexion(self):

        origen = self.origen.get()
        destino = self.destino.get()

        try:

            distancia = int(
                self.entry_distancia.get()
            )

            if origen == destino or distancia <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Error",
                "Seleccione ciudades diferentes "
                "e ingrese una distancia positiva."
            )
            return

        clave = self.clave_conexion(
            origen,
            destino
        )

        self.conexiones[clave] = distancia

        self.entry_distancia.delete(0, tk.END)

        self.reiniciar_resultados()

    def eliminar_conexion(self):

        clave = self.clave_conexion(
            self.origen.get(),
            self.destino.get()
        )

        if clave not in self.conexiones:

            messagebox.showwarning(
                "Advertencia",
                "La conexión no existe."
            )
            return

        del self.conexiones[clave]

        self.reiniciar_resultados()

    def crear_matriz_inicial(self):

        n = len(self.ciudades)

        matriz = [
            [math.inf] * n
            for _ in range(n)
        ]

        for i in range(n):

            matriz[i][i] = 0

        for (origen, destino), distancia in self.conexiones.items():

            i = self.ciudades.index(origen)
            j = self.ciudades.index(destino)

            # Grafo no dirigido
            matriz[i][j] = distancia
            matriz[j][i] = distancia

        return matriz

    def mostrar_matriz(self, tabla, matriz):

        tabla.delete(
            *tabla.get_children()
        )

        for i, fila in enumerate(matriz):

            valores = [
                "∞" if math.isinf(v) else v
                for v in fila
            ]

            tabla.insert(
                "",
                "end",
                values=[self.ciudades[i]] + valores
            )

    # Algoritmo de Floyd-Warshall
    def algoritmo_floyd(self, matriz):

        n = len(matriz)

        dist = [
            fila.copy()
            for fila in matriz
        ]

        siguiente = [
            [None] * n
            for _ in range(n)
        ]

        # Matriz auxiliar para reconstruir rutas
        for i in range(n):

            for j in range(n):

                if not math.isinf(dist[i][j]):
                    siguiente[i][j] = j

        comparaciones = 0
        actualizaciones = 0

        # Programación dinámica
        for k in range(n):

            for i in range(n):

                for j in range(n):

                    comparaciones += 1

                    nueva_distancia = (
                        dist[i][k] + dist[k][j]
                    )

                    if nueva_distancia < dist[i][j]:

                        dist[i][j] = nueva_distancia

                        siguiente[i][j] = siguiente[i][k]

                        actualizaciones += 1

        return (
            dist,
            siguiente,
            comparaciones,
            actualizaciones
        )

    def ejecutar_floyd(self):

        matriz = self.crear_matriz_inicial()

        inicio = time.perf_counter()

        (
            self.distancias,
            self.siguiente,
            comparaciones,
            actualizaciones
        ) = self.algoritmo_floyd(matriz)

        tiempo_calculo = time.perf_counter() - inicio

        self.mostrar_matriz(
            self.tabla_final,
            self.distancias
        )

        self.lbl_operaciones.config(
            text=(
                f"Comparaciones: {comparaciones} | "
                f"Actualizaciones: {actualizaciones}"
            )
        )

        self.lbl_tiempo.config(
            text=f"Tiempo de cálculo: {tiempo_calculo:.6f} s"
        )

        self.lbl_estado.config(
            text="Estado: algoritmo ejecutado correctamente",
            fg="#27ae60"
        )

        self.lbl_ruta.config(
            text="Ruta encontrada: -"
        )

        self.lbl_distancia.config(
            text="Distancia mínima: -"
        )

        self.dibujar_grafo()

    def reconstruir_ruta(self, origen, destino):

        i = self.ciudades.index(origen)
        j = self.ciudades.index(destino)

        if self.siguiente[i][j] is None:

            return []

        ruta = [origen]

        while i != j:

            i = self.siguiente[i][j]

            ruta.append(
                self.ciudades[i]
            )

        return ruta

    def consultar_ruta(self):

        if self.distancias is None:

            messagebox.showwarning(
                "Advertencia",
                "Primero ejecute el algoritmo de Floyd."
            )
            return

        origen = self.consulta_origen.get()
        destino = self.consulta_destino.get()

        i = self.ciudades.index(origen)
        j = self.ciudades.index(destino)

        distancia = self.distancias[i][j]

        ruta = self.reconstruir_ruta(
            origen,
            destino
        )

        if not ruta:

            self.lbl_ruta.config(
                text="Ruta encontrada: no existe conexión"
            )

            self.lbl_distancia.config(
                text="Distancia mínima: ∞"
            )

            self.dibujar_grafo()
            return

        self.lbl_ruta.config(
            text="Ruta encontrada: " + " → ".join(ruta)
        )

        self.lbl_distancia.config(
            text=f"Distancia mínima: {distancia} km"
        )

        self.dibujar_grafo(ruta)

    def dibujar_grafo(self, ruta=None):

        self.canvas.delete("all")

        aristas_ruta = set()

        if ruta:

            for i in range(len(ruta) - 1):

                aristas_ruta.add(
                    self.clave_conexion(
                        ruta[i],
                        ruta[i + 1]
                    )
                )

        # Dibujar conexiones
        for (origen, destino), distancia in self.conexiones.items():

            x1, y1 = self.posiciones[origen]
            x2, y2 = self.posiciones[destino]

            seleccionada = (
                (origen, destino) in aristas_ruta
            )

            color = (
                "#27ae60"
                if seleccionada
                else "#7f8c8d"
            )

            self.canvas.create_line(
                x1, y1, x2, y2,
                fill=color,
                width=5 if seleccionada else 2
            )

            mx = (x1 + x2) / 2
            my = (y1 + y2) / 2

            self.canvas.create_rectangle(
                mx - 23,
                my - 10,
                mx + 23,
                my + 10,
                fill="white",
                outline=""
            )

            self.canvas.create_text(
                mx, my,
                text=str(distancia),
                font=("Arial", 10, "bold"),
                fill=color
            )

        # Dibujar ciudades
        for ciudad, (x, y) in self.posiciones.items():

            color = (
                "#27ae60"
                if ruta and ciudad in ruta
                else "#2980b9"
            )

            self.canvas.create_oval(
                x - 32,
                y - 32,
                x + 32,
                y + 32,
                fill=color,
                outline="#2c3e50",
                width=2
            )

            self.canvas.create_text(
                x, y,
                text=ciudad,
                fill="white",
                font=("Arial", 9, "bold")
            )

    def reiniciar_resultados(self):

        self.distancias = None
        self.siguiente = None

        self.mostrar_matriz(
            self.tabla_inicial,
            self.crear_matriz_inicial()
        )

        self.tabla_final.delete(
            *self.tabla_final.get_children()
        )

        self.lbl_ruta.config(
            text="Ruta encontrada: -"
        )

        self.lbl_distancia.config(
            text="Distancia mínima: -"
        )

        self.lbl_operaciones.config(
            text="Comparaciones: 0 | Actualizaciones: 0"
        )

        self.lbl_tiempo.config(
            text="Tiempo de cálculo: 0 s"
        )

        self.lbl_estado.config(
            text="Estado: listo para ejecutar",
            fg="#2980b9"
        )

        self.dibujar_grafo()


if __name__ == "__main__":

    root = tk.Tk()
    app = FloydApp(root)
    root.mainloop()
