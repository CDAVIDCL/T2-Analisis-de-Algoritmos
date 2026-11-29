
import tkinter as tk
from tkinter import ttk, messagebox
import time


class MochilaApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Problema de la Mochila - Programación Dinámica")
        self.root.geometry("1100x760")
        self.root.configure(bg="#f0f4f8")

        self.objetos = []

        self.crear_interfaz()
        self.cargar_ejemplo()

    def crear_interfaz(self):

        tk.Label(
            self.root,
            text="PROBLEMA DE LA MOCHILA 0/1",
            font=("Arial", 23, "bold"),
            bg="#f0f4f8"
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Algoritmo de Programación Dinámica",
            font=("Arial", 12),
            bg="#f0f4f8"
        ).pack()

        # Formulario de registro de objetos
        formulario = tk.Frame(
            self.root,
            bg="#f0f4f8"
        )
        formulario.pack(pady=12)

        tk.Label(
            formulario,
            text="Objeto:",
            bg="#f0f4f8"
        ).grid(row=0, column=0, padx=5)

        self.entry_nombre = ttk.Entry(
            formulario,
            width=20
        )
        self.entry_nombre.grid(row=0, column=1, padx=5)

        tk.Label(
            formulario,
            text="Peso:",
            bg="#f0f4f8"
        ).grid(row=0, column=2, padx=5)

        self.entry_peso = ttk.Entry(
            formulario,
            width=8
        )
        self.entry_peso.grid(row=0, column=3, padx=5)

        tk.Label(
            formulario,
            text="Beneficio:",
            bg="#f0f4f8"
        ).grid(row=0, column=4, padx=5)

        self.entry_beneficio = ttk.Entry(
            formulario,
            width=8
        )
        self.entry_beneficio.grid(row=0, column=5, padx=5)

        ttk.Button(
            formulario,
            text="Agregar objeto",
            command=self.agregar_objeto
        ).grid(row=0, column=6, padx=5)

        ttk.Button(
            formulario,
            text="Eliminar",
            command=self.eliminar_objeto
        ).grid(row=0, column=7, padx=5)

        ttk.Button(
            formulario,
            text="Cargar ejemplo",
            command=self.cargar_ejemplo
        ).grid(row=0, column=8, padx=5)

        # Tabla de objetos
        self.tabla_objetos = ttk.Treeview(
            self.root,
            columns=("Nombre", "Peso", "Beneficio"),
            show="headings",
            height=5
        )

        for columna in ("Nombre", "Peso", "Beneficio"):

            self.tabla_objetos.heading(
                columna,
                text=columna
            )

            self.tabla_objetos.column(
                columna,
                width=220,
                anchor="center"
            )

        self.tabla_objetos.pack(pady=5)

        # Capacidad máxima
        controles = tk.Frame(
            self.root,
            bg="#f0f4f8"
        )
        controles.pack(pady=10)

        tk.Label(
            controles,
            text="Capacidad máxima:",
            bg="#f0f4f8",
            font=("Arial", 11, "bold")
        ).grid(row=0, column=0, padx=5)

        self.capacidad = ttk.Entry(
            controles,
            width=10
        )

        self.capacidad.grid(row=0, column=1, padx=5)

        ttk.Button(
            controles,
            text="Resolver mochila",
            command=self.resolver_mochila
        ).grid(row=0, column=2, padx=10)

        ttk.Button(
            controles,
            text="Limpiar todo",
            command=self.limpiar
        ).grid(row=0, column=3, padx=5)

        # Matriz de programación dinámica
        tk.Label(
            self.root,
            text="MATRIZ DE PROGRAMACIÓN DINÁMICA",
            font=("Arial", 14, "bold"),
            bg="#f0f4f8"
        ).pack(pady=5)

        frame_matriz = tk.Frame(self.root)
        frame_matriz.pack(padx=20, fill="x")

        self.tabla_matriz = ttk.Treeview(
            frame_matriz,
            show="headings",
            height=7
        )

        scroll_x = ttk.Scrollbar(
            frame_matriz,
            orient="horizontal",
            command=self.tabla_matriz.xview
        )

        scroll_y = ttk.Scrollbar(
            frame_matriz,
            orient="vertical",
            command=self.tabla_matriz.yview
        )

        self.tabla_matriz.configure(
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_y.pack(side="right", fill="y")
        scroll_x.pack(side="bottom", fill="x")

        self.tabla_matriz.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Resultados
        tk.Label(
            self.root,
            text="OBJETOS SELECCIONADOS",
            font=("Arial", 14, "bold"),
            bg="#f0f4f8"
        ).pack(pady=8)

        self.text_resultados = tk.Text(
            self.root,
            width=90,
            height=5,
            font=("Consolas", 11)
        )

        self.text_resultados.pack(pady=5)

        self.lbl_beneficio = tk.Label(
            self.root,
            text="Beneficio máximo: 0",
            font=("Arial", 14, "bold"),
            fg="#27ae60",
            bg="#f0f4f8"
        )
        self.lbl_beneficio.pack(pady=3)

        self.lbl_peso = tk.Label(
            self.root,
            text="Peso utilizado: 0",
            font=("Arial", 11),
            bg="#f0f4f8"
        )
        self.lbl_peso.pack()

        self.lbl_tiempo = tk.Label(
            self.root,
            text="Tiempo de cálculo: 0 s",
            font=("Arial", 11),
            bg="#f0f4f8"
        )
        self.lbl_tiempo.pack(pady=3)

        self.lbl_estado = tk.Label(
            self.root,
            text="Estado: listo para resolver",
            font=("Arial", 12, "bold"),
            fg="#2980b9",
            bg="#f0f4f8"
        )

        self.lbl_estado.pack(pady=5)

    def agregar_objeto(self):

        try:
            nombre = self.entry_nombre.get().strip()
            peso = int(self.entry_peso.get())
            beneficio = int(self.entry_beneficio.get())

            if not nombre or peso <= 0 or beneficio <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Error",
                "Ingrese un nombre, peso y beneficio válidos."
            )

            return

        self.objetos.append(
            (nombre, peso, beneficio)
        )

        self.actualizar_tabla()
        self.limpiar_resultados()

        self.entry_nombre.delete(0, tk.END)
        self.entry_peso.delete(0, tk.END)
        self.entry_beneficio.delete(0, tk.END)

    def eliminar_objeto(self):

        seleccion = self.tabla_objetos.selection()

        if not seleccion:

            messagebox.showwarning(
                "Advertencia",
                "Seleccione un objeto."
            )

            return

        indice = self.tabla_objetos.index(
            seleccion[0]
        )

        self.objetos.pop(indice)

        self.actualizar_tabla()
        self.limpiar_resultados()

    def actualizar_tabla(self):

        self.tabla_objetos.delete(
            *self.tabla_objetos.get_children()
        )

        for objeto in self.objetos:

            self.tabla_objetos.insert(
                "",
                "end",
                values=objeto
            )

    def cargar_ejemplo(self):

        self.objetos = [
            ("Laptop", 4, 40),
            ("Tablet", 3, 30),
            ("Celular", 2, 25),
            ("Cámara", 5, 50),
            ("Audífonos", 1, 15)
        ]

        self.capacidad.delete(0, tk.END)
        self.capacidad.insert(0, "10")

        self.actualizar_tabla()
        self.limpiar_resultados()

    # Algoritmo de programación dinámica
    def algoritmo_mochila(self, capacidad):

        n = len(self.objetos)

        # Crear matriz auxiliar
        dp = [
            [0] * (capacidad + 1)
            for _ in range(n + 1)
        ]

        # Construcción de la matriz
        for i in range(1, n + 1):

            nombre, peso, beneficio = self.objetos[i - 1]

            for w in range(capacidad + 1):

                if peso <= w:

                    incluir = (
                        beneficio
                        + dp[i - 1][w - peso]
                    )

                    excluir = dp[i - 1][w]

                    dp[i][w] = max(
                        incluir,
                        excluir
                    )

                else:

                    dp[i][w] = dp[i - 1][w]

        # Recuperar los objetos seleccionados
        seleccionados = []

        w = capacidad

        for i in range(n, 0, -1):

            if dp[i][w] != dp[i - 1][w]:

                objeto = self.objetos[i - 1]

                seleccionados.append(objeto)

                w -= objeto[1]

        seleccionados.reverse()

        return dp, seleccionados

    def resolver_mochila(self):

        if not self.objetos:

            messagebox.showwarning(
                "Advertencia",
                "Agregue objetos antes de resolver."
            )

            return

        try:

            capacidad = int(self.capacidad.get())

            if capacidad <= 0 or capacidad > 200:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Error",
                "Ingrese una capacidad entre 1 y 200."
            )

            return

        # Medición del tiempo del algoritmo
        inicio = time.perf_counter()

        dp, seleccionados = self.algoritmo_mochila(
            capacidad
        )

        tiempo_calculo = time.perf_counter() - inicio

        beneficio_maximo = dp[-1][capacidad]

        peso_total = sum(
            objeto[1]
            for objeto in seleccionados
        )

        self.mostrar_matriz(dp, capacidad)

        self.text_resultados.delete("1.0", tk.END)

        for nombre, peso, beneficio in seleccionados:

            self.text_resultados.insert(
                tk.END,
                f"{nombre:20} | "
                f"Peso: {peso:3} | "
                f"Beneficio: {beneficio:3}\n"
            )

        if not seleccionados:

            self.text_resultados.insert(
                tk.END,
                "Ningún objeto cabe en la mochila."
            )

        self.lbl_beneficio.config(
            text=f"Beneficio máximo: {beneficio_maximo}"
        )

        self.lbl_peso.config(
            text=(
                f"Peso utilizado: {peso_total}/{capacidad} | "
                f"Capacidad restante: {capacidad - peso_total}"
            )
        )

        self.lbl_tiempo.config(
            text=f"Tiempo de cálculo: {tiempo_calculo:.6f} s"
        )

        self.lbl_estado.config(
            text="Estado: solución óptima encontrada",
            fg="#27ae60"
        )

    def mostrar_matriz(self, dp, capacidad):

        self.tabla_matriz.delete(
            *self.tabla_matriz.get_children()
        )

        columnas = ["Objeto"] + [
            str(i)
            for i in range(capacidad + 1)
        ]

        self.tabla_matriz["columns"] = columnas

        for columna in columnas:

            self.tabla_matriz.heading(
                columna,
                text=columna
            )

            self.tabla_matriz.column(
                columna,
                width=140 if columna == "Objeto" else 48,
                minwidth=48,
                anchor="center",
                stretch=False
            )

        for i, fila in enumerate(dp):

            nombre = (
                "Sin objetos"
                if i == 0
                else self.objetos[i - 1][0]
            )

            self.tabla_matriz.insert(
                "",
                "end",
                values=[nombre] + fila
            )

    def limpiar_resultados(self):

        self.tabla_matriz.delete(
            *self.tabla_matriz.get_children()
        )

        self.tabla_matriz["columns"] = ()

        self.text_resultados.delete("1.0", tk.END)

        self.lbl_beneficio.config(
            text="Beneficio máximo: 0"
        )

        self.lbl_peso.config(
            text="Peso utilizado: 0"
        )

        self.lbl_tiempo.config(
            text="Tiempo de cálculo: 0 s"
        )

        self.lbl_estado.config(
            text="Estado: listo para resolver",
            fg="#2980b9"
        )

    def limpiar(self):

        self.objetos.clear()

        self.actualizar_tabla()
        self.limpiar_resultados()

        self.capacidad.delete(0, tk.END)


if __name__ == "__main__":

    root = tk.Tk()
    app = MochilaApp(root)
    root.mainloop()
