
import tkinter as tk
from tkinter import ttk, messagebox
import time


class SaltoCaballo:

    def __init__(self, root):
        self.root = root
        self.root.title("Salto del Caballo - Backtracking")
        self.root.geometry("1000x800")
        self.root.configure(bg="#f0f4f8")

        self.movimientos = [
            (2, 1), (1, 2),
            (-1, 2), (-2, 1),
            (-2, -1), (-1, -2),
            (1, -2), (2, -1)
        ]

        self.n = 8
        self.fila_inicio = 0
        self.columna_inicio = 0

        self.camino = []
        self.retrocesos = 0
        self.intentos = 0
        self.indice = 0
        self.temporizador = None
        self.ejecutando = False

        self.crear_interfaz()
        self.reiniciar()

    def crear_interfaz(self):

        tk.Label(
            self.root,
            text="SALTO DEL CABALLO",
            font=("Arial", 24, "bold"),
            bg="#f0f4f8"
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Backtracking con heurística de Warnsdorff",
            font=("Arial", 12),
            bg="#f0f4f8"
        ).pack()

        controles = tk.Frame(
            self.root,
            bg="#f0f4f8"
        )
        controles.pack(pady=10)

        tk.Label(
            controles,
            text="Tamaño del tablero:",
            bg="#f0f4f8"
        ).grid(row=0, column=0, padx=5)

        self.tamano = ttk.Combobox(
            controles,
            values=["5", "6", "8"],
            state="readonly",
            width=5
        )

        self.tamano.set("8")
        self.tamano.grid(row=0, column=1, padx=5)

        self.tamano.bind(
            "<<ComboboxSelected>>",
            self.cambiar_tamano
        )

        self.btn_iniciar = ttk.Button(
            controles,
            text="Iniciar recorrido",
            command=self.iniciar
        )
        self.btn_iniciar.grid(row=0, column=2, padx=10)

        ttk.Button(
            controles,
            text="Reiniciar",
            command=self.reiniciar
        ).grid(row=0, column=3, padx=5)

        tk.Label(
            controles,
            text="Velocidad:",
            bg="#f0f4f8"
        ).grid(row=0, column=4, padx=5)

        self.velocidad = tk.Scale(
            controles,
            from_=1,
            to=10,
            orient="horizontal",
            bg="#f0f4f8",
            highlightthickness=0
        )

        self.velocidad.set(8)
        self.velocidad.grid(row=0, column=5)

        tk.Label(
            self.root,
            text="Haz clic en una casilla para elegir la posición inicial",
            bg="#f0f4f8",
            font=("Arial", 11)
        ).pack(pady=5)

        # Área gráfica del tablero
        self.canvas = tk.Canvas(
            self.root,
            width=480,
            height=480,
            bg="white",
            highlightthickness=0
        )

        self.canvas.pack(pady=5)

        self.canvas.bind(
            "<Button-1>",
            self.seleccionar_inicio
        )

        # Indicadores
        estadisticas = tk.Frame(
            self.root,
            bg="#f0f4f8"
        )

        estadisticas.pack(pady=8)

        self.lbl_visitadas = tk.Label(
            estadisticas,
            font=("Arial", 12, "bold"),
            bg="#f0f4f8"
        )

        self.lbl_visitadas.grid(
            row=0, column=0, padx=15, pady=4
        )

        self.lbl_retrocesos = tk.Label(
            estadisticas,
            font=("Arial", 12, "bold"),
            bg="#f0f4f8"
        )

        self.lbl_retrocesos.grid(
            row=0, column=1, padx=15
        )

        self.lbl_intentos = tk.Label(
            estadisticas,
            font=("Arial", 11),
            bg="#f0f4f8"
        )

        self.lbl_intentos.grid(
            row=1, column=0, padx=15
        )

        self.lbl_tiempo = tk.Label(
            estadisticas,
            font=("Arial", 11),
            bg="#f0f4f8"
        )

        self.lbl_tiempo.grid(
            row=1, column=1, padx=15
        )

        self.lbl_estado = tk.Label(
            self.root,
            font=("Arial", 13, "bold"),
            bg="#f0f4f8"
        )

        self.lbl_estado.pack(pady=8)

    def cambiar_tamano(self, event=None):

        self.fila_inicio = 0
        self.columna_inicio = 0

        self.reiniciar()

    def seleccionar_inicio(self, event):

        if self.ejecutando:
            return

        lado = 480 / self.n

        fila = int(event.y / lado)
        columna = int(event.x / lado)

        if 0 <= fila < self.n and 0 <= columna < self.n:

            self.fila_inicio = fila
            self.columna_inicio = columna

            self.reiniciar()

    # Verificar si una casilla es válida
    def es_valido(self, fila, columna):

        return (
            0 <= fila < self.n
            and 0 <= columna < self.n
            and self.tablero[fila][columna] == -1
        )

    # Contar movimientos disponibles
    def grado(self, fila, columna):

        cantidad = 0

        for df, dc in self.movimientos:

            if self.es_valido(
                fila + df,
                columna + dc
            ):
                cantidad += 1

        return cantidad

    # Algoritmo de Backtracking
    def resolver(self, fila, columna, paso):

        self.intentos += 1

        # Caso base: todas las casillas visitadas
        if paso == self.n * self.n:
            return True

        opciones = []

        for df, dc in self.movimientos:

            nueva_fila = fila + df
            nueva_columna = columna + dc

            if self.es_valido(
                nueva_fila,
                nueva_columna
            ):

                opciones.append(
                    (nueva_fila, nueva_columna)
                )

        # Heurística de Warnsdorff
        opciones.sort(
            key=lambda posicion: self.grado(
                posicion[0],
                posicion[1]
            )
        )

        for nf, nc in opciones:

            self.tablero[nf][nc] = paso

            self.camino.append((nf, nc))

            if self.resolver(nf, nc, paso + 1):
                return True

            # Retroceder si no existe solución
            self.tablero[nf][nc] = -1
            self.camino.pop()

            self.retrocesos += 1

        return False

    def dibujar_tablero(self, recorrido):

        self.canvas.delete("all")

        lado = 480 / self.n

        for fila in range(self.n):

            for columna in range(self.n):

                x1 = columna * lado
                y1 = fila * lado
                x2 = x1 + lado
                y2 = y1 + lado

                color = (
                    "#f0d9b5"
                    if (fila + columna) % 2 == 0
                    else "#b58863"
                )

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=color,
                    outline="#666666"
                )

        # Mostrar las casillas recorridas
        for i, (fila, columna) in enumerate(recorrido):

            x1 = columna * lado
            y1 = fila * lado

            color = "#85c1e9"

            if i == 0:
                color = "#2ecc71"

            if i == len(recorrido) - 1 and i > 0:
                color = "#f5b041"

            self.canvas.create_rectangle(
                x1 + 2,
                y1 + 2,
                x1 + lado - 2,
                y1 + lado - 2,
                fill=color,
                outline=""
            )

        # Dibujar conexiones del recorrido
        for i in range(1, len(recorrido)):

            f1, c1 = recorrido[i - 1]
            f2, c2 = recorrido[i]

            self.canvas.create_line(
                c1 * lado + lado / 2,
                f1 * lado + lado / 2,
                c2 * lado + lado / 2,
                f2 * lado + lado / 2,
                fill="#34495e",
                width=2
            )

        # Numerar las casillas visitadas
        for i, (fila, columna) in enumerate(recorrido):

            x = columna * lado + lado / 2
            y = fila * lado + lado / 2

            self.canvas.create_oval(
                x - 14, y - 14,
                x + 14, y + 14,
                fill="white",
                outline="#34495e"
            )

            self.canvas.create_text(
                x, y,
                text=str(i + 1),
                font=("Arial", 10, "bold")
            )

    def reiniciar(self):

        if self.temporizador is not None:

            self.root.after_cancel(self.temporizador)
            self.temporizador = None

        self.ejecutando = False
        self.n = int(self.tamano.get())

        self.tablero = [
            [-1] * self.n
            for _ in range(self.n)
        ]

        self.camino = [
            (self.fila_inicio, self.columna_inicio)
        ]

        self.tablero[
            self.fila_inicio
        ][self.columna_inicio] = 0

        self.retrocesos = 0
        self.intentos = 0
        self.indice = 1

        self.lbl_visitadas.config(
            text=f"Casillas visitadas: 1/{self.n**2}"
        )

        self.lbl_retrocesos.config(
            text="Retrocesos: 0"
        )

        self.lbl_intentos.config(
            text="Llamadas recursivas: 0"
        )

        self.lbl_tiempo.config(
            text="Tiempo de cálculo: 0 s"
        )

        self.lbl_estado.config(
            text="Estado: listo para iniciar",
            fg="#2980b9"
        )

        self.btn_iniciar.config(state="normal")
        self.tamano.config(state="readonly")

        self.dibujar_tablero(self.camino)

    def iniciar(self):

        if self.ejecutando:
            return

        self.reiniciar()

        # En tableros impares, el inicio debe
        # pertenecer al color mayoritario.
        if (
            self.n % 2 == 1
            and (self.fila_inicio + self.columna_inicio) % 2 != 0
        ):

            messagebox.showwarning(
                "Posición no válida",
                "En un tablero impar, selecciona una "
                "casilla del mismo color que la esquina superior izquierda."
            )
            return

        self.ejecutando = True

        self.btn_iniciar.config(state="disabled")
        self.tamano.config(state="disabled")

        inicio = time.perf_counter()

        solucion = self.resolver(
            self.fila_inicio,
            self.columna_inicio,
            1
        )

        tiempo_calculo = time.perf_counter() - inicio

        self.lbl_tiempo.config(
            text=f"Tiempo de cálculo: {tiempo_calculo:.6f} s"
        )

        self.lbl_retrocesos.config(
            text=f"Retrocesos: {self.retrocesos}"
        )

        self.lbl_intentos.config(
            text=f"Llamadas recursivas: {self.intentos}"
        )

        if not solucion:

            self.ejecutando = False
            self.btn_iniciar.config(state="normal")
            self.tamano.config(state="readonly")

            self.lbl_estado.config(
                text="Estado: no se encontró solución",
                fg="red"
            )

            messagebox.showwarning(
                "Resultado",
                "No se encontró un recorrido completo."
            )

            return

        self.lbl_estado.config(
            text="Estado: recorrido en ejecución...",
            fg="#e67e22"
        )

        self.animar()

    def animar(self):

        self.temporizador = None

        if not self.ejecutando:
            return

        if self.indice > len(self.camino):

            self.ejecutando = False

            self.btn_iniciar.config(state="normal")
            self.tamano.config(state="readonly")

            self.lbl_estado.config(
                text="Estado: recorrido completado correctamente",
                fg="#27ae60"
            )

            messagebox.showinfo(
                "Recorrido completado",
                f"Se visitaron las {self.n**2} casillas "
                "sin repetir ninguna."
            )

            return

        recorrido = self.camino[:self.indice]

        self.dibujar_tablero(recorrido)

        self.lbl_visitadas.config(
            text=f"Casillas visitadas: {self.indice}/{self.n**2}"
        )

        self.indice += 1

        demora = 1050 - self.velocidad.get() * 100

        self.temporizador = self.root.after(
            demora,
            self.animar
        )


if __name__ == "__main__":

    root = tk.Tk()
    app = SaltoCaballo(root)
    root.mainloop()
