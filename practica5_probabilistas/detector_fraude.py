
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import csv
import math
import time


class DetectorFraude:

    def __init__(self, root):

        self.root = root
        self.root.title("Detector Probabilista de Fraude Bancario")
        self.root.geometry("1150x850")
        self.root.state("zoomed")
        self.root.configure(bg="#f0f4f8")

        self.historial = []

        # Probabilidades iniciales simuladas
        self.prob_fraude = 0.10
        self.prob_normal = 0.90

        # Probabilidades condicionales simuladas
        # (P(evidencia|fraude), P(evidencia|normal))
        self.probabilidades = {

            "monto": {
                "Bajo": (0.15, 0.70),
                "Medio": (0.30, 0.25),
                "Alto": (0.55, 0.05)
            },

            "hora": {
                "Habitual": (0.25, 0.90),
                "Inusual": (0.75, 0.10)
            },

            "frecuencia": {
                "Baja": (0.15, 0.75),
                "Media": (0.30, 0.20),
                "Alta": (0.55, 0.05)
            },

            "ubicacion": {
                "Habitual": (0.20, 0.90),
                "Otra ciudad": (0.35, 0.08),
                "Extranjero": (0.45, 0.02)
            }
        }

        self.crear_interfaz()
        self.actualizar_grafico()

    def crear_interfaz(self):

        tk.Label(
            self.root,
            text="DETECTOR PROBABILISTA DE FRAUDE BANCARIO",
            font=("Arial", 22, "bold"),
            bg="#f0f4f8"
        ).pack(pady=10)

        tk.Label(
            self.root,
            text="Modelo de probabilidades condicionales - Naive Bayes",
            font=("Arial", 12),
            bg="#f0f4f8"
        ).pack()

        formulario = tk.LabelFrame(
            self.root,
            text="REGISTRO DE TRANSACCIÓN",
            font=("Arial", 11, "bold"),
            bg="#f0f4f8"
        )

        formulario.pack(pady=10, padx=20)

        campos = [
            "Cliente:",
            "Monto (S/):",
            "Hora (0-23):",
            "Movimientos recientes:"
        ]

        self.entradas = []

        for i, campo in enumerate(campos):

            tk.Label(
                formulario,
                text=campo,
                bg="#f0f4f8"
            ).grid(
                row=i,
                column=0,
                sticky="e",
                padx=10,
                pady=4
            )

            entrada = ttk.Entry(
                formulario,
                width=25
            )

            entrada.grid(
                row=i,
                column=1,
                padx=10,
                pady=4
            )

            self.entradas.append(entrada)

        tk.Label(
            formulario,
            text="Ubicación:",
            bg="#f0f4f8"
        ).grid(row=4, column=0, sticky="e", padx=10)

        self.ubicacion = ttk.Combobox(
            formulario,
            values=[
                "Habitual",
                "Otra ciudad",
                "Extranjero"
            ],
            state="readonly",
            width=22
        )

        self.ubicacion.current(0)
        self.ubicacion.grid(row=4, column=1, pady=4)

        ttk.Button(
            formulario,
            text="ANALIZAR RIESGO",
            command=self.analizar
        ).grid(
            row=5,
            column=0,
            columnspan=2,
            pady=10
        )

        # Indicadores visuales
        resultados = tk.Frame(
            self.root,
            bg="#f0f4f8"
        )
        resultados.pack(pady=5)

        self.lbl_probabilidad = tk.Label(
            resultados,
            text="Probabilidad de fraude: -",
            font=("Arial", 16, "bold"),
            bg="#f0f4f8"
        )
        self.lbl_probabilidad.pack()

        self.lbl_riesgo = tk.Label(
            resultados,
            text="SIN ANALIZAR",
            font=("Arial", 18, "bold"),
            bg="#7f8c8d",
            fg="white",
            width=25
        )
        self.lbl_riesgo.pack(pady=5)

        self.lbl_tiempo = tk.Label(
            resultados,
            text="Tiempo de cálculo: 0 s",
            bg="#f0f4f8"
        )
        self.lbl_tiempo.pack()

        # Historial de operaciones
        tk.Label(
            self.root,
            text="HISTORIAL DE TRANSACCIONES",
            font=("Arial", 14, "bold"),
            bg="#f0f4f8"
        ).pack(pady=5)

        frame_tabla = tk.Frame(self.root)
        frame_tabla.pack(padx=20, fill="x")

        columnas = (
            "Cliente",
            "Monto",
            "Hora",
            "Frecuencia",
            "Ubicacion",
            "Probabilidad",
            "Riesgo"
        )

        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=columnas,
            show="headings",
            height=7
        )

        anchos = [150, 100, 70, 100, 130, 110, 100]

        for columna, ancho in zip(columnas, anchos):

            self.tabla.heading(
                columna,
                text=columna
            )

            self.tabla.column(
                columna,
                width=ancho,
                anchor="center"
            )

        scroll = ttk.Scrollbar(
            frame_tabla,
            orient="vertical",
            command=self.tabla.yview
        )

        self.tabla.configure(
            yscrollcommand=scroll.set
        )

        scroll.pack(side="right", fill="y")

        self.tabla.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.tabla.tag_configure(
            "BAJO",
            background="#d5f5e3"
        )

        self.tabla.tag_configure(
            "MEDIO",
            background="#fcf3cf"
        )

        self.tabla.tag_configure(
            "ALTO",
            background="#fadbd8"
        )

        # Gráfico estadístico
        tk.Label(
            self.root,
            text="DISTRIBUCIÓN DE NIVELES DE RIESGO",
            font=("Arial", 13, "bold"),
            bg="#f0f4f8"
        ).pack(pady=5)

        self.canvas = tk.Canvas(
            self.root,
            width=650,
            height=150,
            bg="white",
            highlightthickness=0
        )

        self.canvas.pack()

        self.lbl_estadisticas = tk.Label(
            self.root,
            font=("Arial", 11, "bold"),
            bg="#f0f4f8"
        )
        self.lbl_estadisticas.pack(pady=5)

        controles = tk.Frame(
            self.root,
            bg="#f0f4f8"
        )
        controles.pack(pady=5)

        ttk.Button(
            controles,
            text="Generar reporte de sospechosas",
            command=self.generar_reporte
        ).grid(row=0, column=0, padx=10)

        ttk.Button(
            controles,
            text="Cargar datos de prueba",
            command=self.cargar_pruebas
        ).grid(row=0, column=1, padx=10)

        ttk.Button(
            controles,
            text="Limpiar historial",
            command=self.limpiar
        ).grid(row=0, column=2, padx=10)

    # Clasificación de las evidencias
    def categorizar(self, monto, hora, frecuencia, ubicacion):

        if monto < 1000:
            categoria_monto = "Bajo"

        elif monto < 5000:
            categoria_monto = "Medio"

        else:
            categoria_monto = "Alto"

        categoria_hora = (
            "Inusual"
            if hora < 6 or hora >= 23
            else "Habitual"
        )

        if frecuencia < 5:
            categoria_frecuencia = "Baja"

        elif frecuencia < 10:
            categoria_frecuencia = "Media"

        else:
            categoria_frecuencia = "Alta"

        return {

            "monto": categoria_monto,
            "hora": categoria_hora,
            "frecuencia": categoria_frecuencia,
            "ubicacion": ubicacion
        }

    # Modelo de Naive Bayes
    def calcular_probabilidad(self, evidencias):

        fraude = self.prob_fraude
        normal = self.prob_normal

        for variable, categoria in evidencias.items():

            p_fraude, p_normal = (
                self.probabilidades[variable][categoria]
            )

            fraude *= p_fraude
            normal *= p_normal

        # Normalización mediante el teorema de Bayes
        probabilidad = fraude / (fraude + normal)

        return probabilidad * 100

    def analizar(self):

        try:

            cliente = self.entradas[0].get().strip()

            monto = float(self.entradas[1].get())

            hora = int(self.entradas[2].get())

            frecuencia = int(self.entradas[3].get())

            ubicacion = self.ubicacion.get()

            if (
                not cliente
                or not math.isfinite(monto)
                or monto <= 0
                or not 0 <= hora <= 23
                or frecuencia < 0
            ):
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Error",
                "Ingrese correctamente los datos."
            )
            return

        self.procesar_transaccion(
            cliente,
            monto,
            hora,
            frecuencia,
            ubicacion
        )

    def procesar_transaccion(
        self,
        cliente,
        monto,
        hora,
        frecuencia,
        ubicacion
    ):

        inicio = time.perf_counter()

        evidencias = self.categorizar(
            monto,
            hora,
            frecuencia,
            ubicacion
        )

        probabilidad = self.calcular_probabilidad(
            evidencias
        )

        tiempo_calculo = time.perf_counter() - inicio

        if probabilidad < 35:

            riesgo = "BAJO"
            color = "#27ae60"

        elif probabilidad < 70:

            riesgo = "MEDIO"
            color = "#d68910"

        else:

            riesgo = "ALTO"
            color = "#c0392b"

        registro = {

            "Fecha": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "Cliente": cliente,
            "Monto": monto,
            "Hora": hora,
            "Frecuencia": frecuencia,
            "Ubicacion": ubicacion,
            "Probabilidad": round(probabilidad, 4),
            "Riesgo": riesgo
        }

        self.historial.append(registro)

        self.lbl_probabilidad.config(
            text=f"Probabilidad de fraude: {probabilidad:.2f}%"
        )

        self.lbl_riesgo.config(
            text=f"RIESGO {riesgo}",
            bg=color
        )

        self.lbl_tiempo.config(
            text=f"Tiempo de cálculo: {tiempo_calculo:.6f} s"
        )

        self.tabla.insert(
            "",
            "end",
            values=(
                cliente,
                f"S/ {monto:.2f}",
                hora,
                frecuencia,
                ubicacion,
                f"{probabilidad:.2f}%",
                riesgo
            ),
            tags=(riesgo,)
        )

        self.actualizar_grafico()

    def actualizar_grafico(self):

        self.canvas.delete("all")

        niveles = ["BAJO", "MEDIO", "ALTO"]

        cantidades = [

            sum(
                1 for registro in self.historial
                if registro["Riesgo"] == nivel
            )

            for nivel in niveles
        ]

        colores = [
            "#27ae60",
            "#d68910",
            "#c0392b"
        ]

        maximo = max(1, *cantidades)

        for i, cantidad in enumerate(cantidades):

            x1 = 70 + i * 200
            x2 = x1 + 110

            altura = cantidad / maximo * 95

            self.canvas.create_rectangle(
                x1,
                120 - altura,
                x2,
                120,
                fill=colores[i],
                outline=""
            )

            self.canvas.create_text(
                (x1 + x2) / 2,
                108 - altura,
                text=str(cantidad),
                font=("Arial", 11, "bold")
            )

            self.canvas.create_text(
                (x1 + x2) / 2,
                137,
                text=niveles[i],
                font=("Arial", 10, "bold")
            )

        self.lbl_estadisticas.config(

            text=(
                f"Total: {len(self.historial)} | "
                f"Bajo: {cantidades[0]} | "
                f"Medio: {cantidades[1]} | "
                f"Alto: {cantidades[2]}"
            )
        )

    def generar_reporte(self):

        # Se consideran sospechosas las operaciones
        # de riesgo medio o alto
        sospechosas = [

            registro
            for registro in self.historial

            if registro["Riesgo"] in ("MEDIO", "ALTO")
        ]

        if not sospechosas:

            messagebox.showwarning(
                "Advertencia",
                "No existen transacciones sospechosas."
            )
            return

        archivo = filedialog.asksaveasfilename(

            initialfile="reporte_transacciones_sospechosas.csv",

            defaultextension=".csv",

            filetypes=[
                ("Archivo CSV", "*.csv")
            ]
        )

        if not archivo:
            return

        try:

            with open(
                archivo,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as f:

                escritor = csv.DictWriter(
                    f,
                    fieldnames=list(sospechosas[0].keys()),
                    delimiter=";"
                )

                escritor.writeheader()
                escritor.writerows(sospechosas)

        except OSError as error:

            messagebox.showerror(
                "Error",
                str(error)
            )
            return

        messagebox.showinfo(

            "Reporte generado",

            f"Se exportaron {len(sospechosas)} "
            "transacciones sospechosas."
        )

    def cargar_pruebas(self):

        pruebas = [

            ("Ana Torres", 150, 12, 2, "Habitual"),

            ("Luis Ramos", 2000, 2, 6, "Habitual"),

            ("Pedro Flores", 15000, 2, 15, "Extranjero"),

            ("Maria Diaz", 500, 15, 1, "Habitual"),

            ("Jose Perez", 3000, 2, 5, "Habitual"),

            ("Lucia Cruz", 8000, 3, 12, "Otra ciudad")
        ]

        for prueba in pruebas:

            self.procesar_transaccion(*prueba)

    def limpiar(self):

        self.historial.clear()

        self.tabla.delete(
            *self.tabla.get_children()
        )

        self.lbl_probabilidad.config(
            text="Probabilidad de fraude: -"
        )

        self.lbl_riesgo.config(
            text="SIN ANALIZAR",
            bg="#7f8c8d"
        )

        self.lbl_tiempo.config(
            text="Tiempo de cálculo: 0 s"
        )

        self.actualizar_grafico()


if __name__ == "__main__":

    root = tk.Tk()
    app = DetectorFraude(root)
    root.mainloop()
