
import tkinter as tk
from tkinter import ttk, messagebox
import time


class TorresHanoi:
    def __init__(self, root):
        self.root = root
        self.root.title("Torres de Hanoi - Backtracking")
        self.root.geometry("950x650")
        self.root.configure(bg="#f0f4f8")

        self.torres = [[], [], []]
        self.movimientos = []
        self.indice = 0
        self.ejecutando = False
        self.temporizador = None

        self.colores = [
            "#3498db", "#2ecc71", "#e74c3c",
            "#f39c12", "#9b59b6", "#1abc9c",
            "#e67e22", "#34495e"
        ]

        self.crear_interfaz()
        self.reiniciar()

    def crear_interfaz(self):
        tk.Label(
            self.root,
            text="TORRES DE HANOI",
            font=("Arial", 24, "bold"),
            bg="#f0f4f8"
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Algoritmo recursivo - Backtracking",
            font=("Arial", 12),
            bg="#f0f4f8"
        ).pack()

        controles = tk.Frame(
            self.root, bg="#f0f4f8"
        )
        controles.pack(pady=15)

        tk.Label(
            controles,
            text="Número de discos:",
            bg="#f0f4f8"
        ).grid(row=0, column=0, padx=5)

        self.cantidad = tk.IntVar(value=3)

        self.selector = ttk.Spinbox(
            controles,
            from_=1,
            to=8,
            width=5,
            textvariable=self.cantidad,
            state="readonly",
            command=self.reiniciar
        )
        self.selector.grid(row=0, column=1, padx=5)

        self.btn_iniciar = ttk.Button(
            controles,
            text="Iniciar simulación",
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
        self.velocidad.set(5)
        self.velocidad.grid(row=0, column=5)

        # Área gráfica
        self.canvas = tk.Canvas(
            self.root,
            width=880,
            height=350,
            bg="white",
            highlightthickness=1
        )
        self.canvas.pack(pady=10)

        # Indicadores de resultados
        estadisticas = tk.Frame(
            self.root, bg="#f0f4f8"
        )
        estadisticas.pack(pady=10)

        self.lbl_movimientos = tk.Label(
            estadisticas,
            text="Movimientos realizados: 0",
            font=("Arial", 12, "bold"),
            bg="#f0f4f8"
        )
        self.lbl_movimientos.grid(
            row=0, column=0, padx=15, pady=5
        )

        self.lbl_minimo = tk.Label(
            estadisticas,
            font=("Arial", 12, "bold"),
            bg="#f0f4f8"
        )
        self.lbl_minimo.grid(
            row=0, column=1, padx=15
        )

        self.lbl_tiempo = tk.Label(
            estadisticas,
            text="Tiempo de cálculo: 0 s",
            font=("Arial", 11),
            bg="#f0f4f8"
        )
        self.lbl_tiempo.grid(
            row=1, column=0, padx=15
        )

        self.lbl_animacion = tk.Label(
            estadisticas,
            text="Tiempo de simulación: 0 s",
            font=("Arial", 11),
            bg="#f0f4f8"
        )
        self.lbl_animacion.grid(
            row=1, column=1, padx=15
        )

        self.lbl_estado = tk.Label(
            self.root,
            text="Estado: listo para iniciar",
            font=("Arial", 13, "bold"),
            fg="#2980b9",
            bg="#f0f4f8"
        )
        self.lbl_estado.pack(pady=10)

    # Algoritmo recursivo de Torres de Hanoi
    def hanoi(self, n, origen, auxiliar, destino):
        if n == 0:
            return

        # Trasladar n-1 discos a la torre auxiliar
        self.hanoi(n - 1, origen, destino, auxiliar)

        # Trasladar el disco mayor al destino
        self.movimientos.append((origen, destino))

        # Trasladar los discos restantes al destino
        self.hanoi(n - 1, auxiliar, origen, destino)

    def dibujar_torres(self):
        self.canvas.delete("all")

        posiciones = [150, 440, 730]
        nombres = [
            "A - Origen",
            "B - Auxiliar",
            "C - Destino"
        ]

        for i, x in enumerate(posiciones):
            # Poste vertical
            self.canvas.create_rectangle(
                x - 7, 45,
                x + 7, 285,
                fill="#7f8c8d",
                outline=""
            )

            # Base de la torre
            self.canvas.create_rectangle(
                x - 125, 285,
                x + 125, 300,
                fill="#34495e",
                outline=""
            )

            self.canvas.create_text(
                x, 325,
                text=nombres[i],
                font=("Arial", 12, "bold")
            )

            # Dibujar los discos
            for nivel, disco in enumerate(self.torres[i]):
                ancho = 45 + disco * 24
                altura = 27

                y2 = 285 - nivel * altura
                y1 = y2 - altura

                self.canvas.create_rectangle(
                    x - ancho / 2,
                    y1,
                    x + ancho / 2,
                    y2,
                    fill=self.colores[disco - 1],
                    outline="#2c3e50",
                    width=1
                )

                self.canvas.create_text(
                    x,
                    (y1 + y2) / 2,
                    text=str(disco),
                    fill="white",
                    font=("Arial", 11, "bold")
                )

    def reiniciar(self):
        if self.temporizador is not None:
            self.root.after_cancel(self.temporizador)
            self.temporizador = None

        self.ejecutando = False
        n = self.cantidad.get()

        self.torres = [
            list(range(n, 0, -1)),
            [],
            []
        ]

        self.movimientos = []
        self.indice = 0

        self.lbl_movimientos.config(
            text="Movimientos realizados: 0"
        )

        self.lbl_minimo.config(
            text=f"Movimientos mínimos: {2**n - 1}"
        )

        self.lbl_tiempo.config(
            text="Tiempo de cálculo: 0 s"
        )

        self.lbl_animacion.config(
            text="Tiempo de simulación: 0 s"
        )

        self.lbl_estado.config(
            text="Estado: listo para iniciar",
            fg="#2980b9"
        )

        self.btn_iniciar.config(state="normal")
        self.selector.config(state="readonly")

        self.dibujar_torres()

    def iniciar(self):
        if self.ejecutando:
            return

        self.reiniciar()

        n = self.cantidad.get()

        self.ejecutando = True
        self.btn_iniciar.config(state="disabled")
        self.selector.config(state="disabled")

        self.lbl_estado.config(
            text="Estado: simulación en ejecución...",
            fg="#e67e22"
        )

        # Medir el tiempo de cálculo del algoritmo
        inicio = time.perf_counter()

        self.hanoi(n, 0, 1, 2)

        tiempo_calculo = time.perf_counter() - inicio

        self.lbl_tiempo.config(
            text=f"Tiempo de cálculo: {tiempo_calculo:.6f} s"
        )

        self.inicio_animacion = time.perf_counter()

        self.animar()

    def animar(self):
        self.temporizador = None

        if not self.ejecutando:
            return

        if self.indice >= len(self.movimientos):
            tiempo_total = (
                time.perf_counter() - self.inicio_animacion
            )

            self.lbl_animacion.config(
                text=f"Tiempo de simulación: {tiempo_total:.4f} s"
            )

            self.lbl_estado.config(
                text="Estado: solución completada correctamente",
                fg="#27ae60"
            )

            self.ejecutando = False
            self.btn_iniciar.config(state="normal")
            self.selector.config(state="readonly")

            messagebox.showinfo(
                "Simulación completada",
                f"Problema resuelto en {self.indice} movimientos."
            )
            return

        origen, destino = self.movimientos[self.indice]

        disco = self.torres[origen].pop()
        self.torres[destino].append(disco)

        self.indice += 1

        self.lbl_movimientos.config(
            text=f"Movimientos realizados: {self.indice}"
        )

        self.dibujar_torres()

        demora = 1100 - self.velocidad.get() * 100

        self.temporizador = self.root.after(
            demora,
            self.animar
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = TorresHanoi(root)
    root.mainloop()
