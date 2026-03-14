import tkinter as tk
from tkinter import ttk, messagebox
from servicios.garaje_servicio import GarajeServicio


class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.servicio = GarajeServicio()

        # Configuración de la ventana principal
        self.root.title("🚗 Sistema de Gestión de Garaje")
        self.root.geometry("700x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self._construir_interfaz()

    def _construir_interfaz(self):
        # ── Título ──────────────────────────────────────────────
        titulo = tk.Label(
            self.root,
            text="🚗 Sistema de Gestión de Garaje",
            font=("Segoe UI", 18, "bold"),
            bg="#1e1e2e",
            fg="#cba6f7"
        )
        titulo.pack(pady=(20, 5))

        subtitulo = tk.Label(
            self.root,
            text="Registro de vehículos",
            font=("Segoe UI", 10),
            bg="#1e1e2e",
            fg="#a6adc8"
        )
        subtitulo.pack(pady=(0, 15))

        # ── Formulario ──────────────────────────────────────────
        frame_form = tk.Frame(self.root, bg="#313244", bd=0, relief="flat")
        frame_form.pack(padx=30, fill="x")

        # Campos del formulario
        campos = [
            ("Placa:", "entry_placa"),
            ("Marca:", "entry_marca"),
            ("Propietario:", "entry_propietario"),
        ]

        for i, (label_texto, attr_name) in enumerate(campos):
            frame_fila = tk.Frame(frame_form, bg="#313244")
            frame_fila.pack(fill="x", padx=20, pady=8)

            label = tk.Label(
                frame_fila,
                text=label_texto,
                width=12,
                anchor="w",
                font=("Segoe UI", 10, "bold"),
                bg="#313244",
                fg="#cdd6f4"
            )
            label.pack(side="left")

            entry = tk.Entry(
                frame_fila,
                font=("Segoe UI", 10),
                bg="#45475a",
                fg="#cdd6f4",
                insertbackground="#cba6f7",
                relief="flat",
                width=35
            )
            entry.pack(side="left", ipady=5, padx=(5, 0))
            setattr(self, attr_name, entry)

        # ── Botones ─────────────────────────────────────────────
        frame_botones = tk.Frame(self.root, bg="#1e1e2e")
        frame_botones.pack(pady=15)

        btn_agregar = tk.Button(
            frame_botones,
            text="➕  Agregar Vehículo",
            command=self._agregar_vehiculo,
            font=("Segoe UI", 10, "bold"),
            bg="#cba6f7",
            fg="#1e1e2e",
            activebackground="#b4befe",
            activeforeground="#1e1e2e",
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2"
        )
        btn_agregar.pack(side="left", padx=10)

        btn_limpiar = tk.Button(
            frame_botones,
            text="🧹  Limpiar",
            command=self._limpiar_campos,
            font=("Segoe UI", 10, "bold"),
            bg="#45475a",
            fg="#cdd6f4",
            activebackground="#585b70",
            activeforeground="#cdd6f4",
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2"
        )
        btn_limpiar.pack(side="left", padx=10)

        # ── Tabla ───────────────────────────────────────────────
        frame_tabla = tk.Frame(self.root, bg="#1e1e2e")
        frame_tabla.pack(padx=30, fill="both", expand=True, pady=(0, 20))

        label_lista = tk.Label(
            frame_tabla,
            text="Vehículos registrados",
            font=("Segoe UI", 10, "bold"),
            bg="#1e1e2e",
            fg="#a6e3a1"
        )
        label_lista.pack(anchor="w", pady=(0, 5))

        # Estilo de la tabla
        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Treeview",
            background="#313244",
            foreground="#cdd6f4",
            rowheight=28,
            fieldbackground="#313244",
            font=("Segoe UI", 9)
        )
        style.configure(
            "Treeview.Heading",
            background="#45475a",
            foreground="#cba6f7",
            font=("Segoe UI", 9, "bold"),
            relief="flat"
        )
        style.map("Treeview", background=[("selected", "#585b70")])

        columnas = ("placa", "marca", "propietario")
        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=columnas,
            show="headings",
            height=7
        )

        self.tabla.heading("placa", text="🪪  Placa")
        self.tabla.heading("marca", text="🚘  Marca")
        self.tabla.heading("propietario", text="👤  Propietario")

        self.tabla.column("placa", width=150, anchor="center")
        self.tabla.column("marca", width=200, anchor="center")
        self.tabla.column("propietario", width=250, anchor="center")

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)

        self.tabla.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ── Contador ────────────────────────────────────────────
        self.label_contador = tk.Label(
            self.root,
            text="Total de vehículos: 0",
            font=("Segoe UI", 9),
            bg="#1e1e2e",
            fg="#a6adc8"
        )
        self.label_contador.pack(pady=(0, 10))

    def _agregar_vehiculo(self):
        placa = self.entry_placa.get().strip()
        marca = self.entry_marca.get().strip()
        propietario = self.entry_propietario.get().strip()

        try:
            vehiculo = self.servicio.agregar_vehiculo(placa, marca, propietario)
            self.tabla.insert("", "end", values=(vehiculo.placa, vehiculo.marca, vehiculo.propietario))
            self.label_contador.config(text=f"Total de vehículos: {self.servicio.total_vehiculos()}")
            self._limpiar_campos()
            messagebox.showinfo("Éxito", f"Vehículo con placa '{vehiculo.placa}' registrado correctamente.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def _limpiar_campos(self):
        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_propietario.delete(0, tk.END)
        self.entry_placa.focus()
