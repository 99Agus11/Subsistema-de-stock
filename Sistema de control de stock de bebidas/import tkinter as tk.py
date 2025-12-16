import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3
import os

# ----------------- CONFIG -----------------
DB_NAME = "bebidas.db"
STOCK_MINIMO = 5
IMG_PATH = "./img"  # asegurate de tener esta carpeta con los iconos


class StockBebidas:
    def __init__(self, root):
        self.root = root
        self.root.title("Control de Stock - Bebidas")
        self.root.geometry("900x600")
        # icon si existe
        try:
            self.root.iconbitmap(os.path.join(IMG_PATH, "stock.ico"))
        except Exception:
            pass

        # Colors (manteniendo tu esquema)
        self.color_fondo = "#FDEBD0"
        self.color_principal = "#E8DAEF"
        self.color_violeta = "#6C3483"
        self.color_boton = "#DEB4DE"

        # Conexión a DB
        self.conn = sqlite3.connect(DB_NAME)
        self.cursor = self.conn.cursor()
        self.crear_tabla()

        # Cargar iconos (si no existen, no falla)
        def load_icon(name, size=(60, 60)):
            path_png = os.path.join(IMG_PATH, name)
            try:
                img = Image.open(path_png).resize(size)
                return ImageTk.PhotoImage(img)
            except Exception:
                return None

        self.ico_agregar = load_icon("agregar.png")
        self.ico_buscar = load_icon("buscar.png")
        self.ico_stock = load_icon("stock.png")
        self.ico_editar = load_icon("editar.png")
        self.ico_eliminar = load_icon("eliminar.png")
        self.ico_salir = load_icon("salir.png")
        self.icon_ayuda = ImageTk.PhotoImage(Image.open("./img/ayuda.png").resize((60, 60)))

        # Ventana principal (menu)
        self._build_main_menu()

    # ----------------- DB -----------------
    def crear_tabla(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS bebidas(
                codigo TEXT PRIMARY KEY,
                nombre TEXT NOT NULL,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                tipo TEXT NOT NULL
            )
        """)
        self.conn.commit()

    # ----------------- MAIN MENU -----------------
    def _build_main_menu(self):
    # Limpiar root
        for w in self.root.winfo_children():
            w.destroy()

        frame_menu = tk.Frame(self.root, bg=self.color_principal)
        frame_menu.pack(fill="both", expand=True)

        tk.Label(
            frame_menu,
            text="Sistema de Control de Stock de Bebidas",
            font=("Arial", 20, "bold"),
            bg=self.color_principal,
            fg=self.color_violeta
        ).pack(pady=20)

        frame_botones = tk.Frame(frame_menu, bg=self.color_principal)
        frame_botones.pack()

        # Botones principales con iconos
        btn_agregar = tk.Button(
            frame_botones,
            image=self.ico_agregar,
            text="Agregar\nProducto",
            compound="top",
            bg=self.color_boton,
            fg="black",
            width=160,
            height=160,
            command=self.abrir_ventana_agregar
        )
        btn_agregar.grid(row=0, column=0, padx=20, pady=12)

        btn_buscar = tk.Button(
            frame_botones,
            image=self.ico_buscar,
            text="Buscar\nProducto",
            compound="top",
            bg=self.color_boton,
            fg="black",
            width=160,
            height=160,
            command=self.abrir_ventana_buscar
        )
        btn_buscar.grid(row=0, column=1, padx=20, pady=12)

        btn_stock = tk.Button(
            frame_botones,
            image=self.ico_stock,
            text="Ver\nStock",
            compound="top",
            bg=self.color_boton,
            fg="black",
            width=160,
            height=160,
            command=self.abrir_ventana_stock
        )
        btn_stock.grid(row=0, column=2, padx=20, pady=12)

        btn_editar = tk.Button(
            frame_botones,
            image=self.ico_editar,
            text="Editar /\nEliminar",
            compound="top",
            bg=self.color_boton,
            fg="black",
            width=160,
            height=160,
            command=self.abrir_ventana_buscar
        )
        btn_editar.grid(row=1, column=0, padx=20, pady=12)

        btn_registrar_venta = tk.Button(
            frame_botones,
            image=self.ico_eliminar,
            text="Registrar\nVenta",
            compound="top",
            bg=self.color_boton,
            fg="black",
            width=160,
            height=160,
            command=self.registrar_venta
        )
        btn_registrar_venta.grid(row=1, column=1, padx=20, pady=12)

        btn_ayuda = tk.Button(
            frame_botones,
            image=self.icon_ayuda,
            text="Ayuda",
            compound="top",
            bg=self.color_boton,
            fg="black",
            font=("Arial", 10, "bold"),
            width=160,
            height=160,
            command=self.mostrar_ayuda
        )
        btn_ayuda.grid(row=1, column=2, padx=20, pady=12)

        # Botón salir (abajo centrado)
        frame_salir = tk.Frame(frame_menu, bg=self.color_principal)
        frame_salir.pack(pady=15)

        btn_salir = tk.Button(
            frame_salir,
            image=self.ico_salir,
            text="Salir",
            compound="top",
            bg="#E8DAEF",
            fg="black",
            width=120,
            height=100,
            command=self.root.quit
        )
        btn_salir.pack()


    # ----------------- VENTANA AGREGAR -----------------
    def abrir_ventana_agregar(self):
        win = tk.Toplevel(self.root)
        win.title("Agregar Producto")
        win.geometry("420x380")
        win.resizable(False, False)
        win.configure(bg=self.color_fondo)
        try:
            win.iconbitmap(os.path.join(IMG_PATH, "agregar.ico"))
        except Exception:
            pass

        tk.Label(win, text="Agregar Producto", font=("Arial", 14, "bold"), bg=self.color_fondo, fg=self.color_violeta).pack(pady=8)

        frm = tk.Frame(win, bg=self.color_fondo, padx=12, pady=6)
        frm.pack(fill="both", expand=True)

        # Campos uno debajo del otro
        tk.Label(frm, text="Código:", bg=self.color_fondo).grid(row=0, column=0, sticky="e", pady=6)
        entry_codigo = tk.Entry(frm, width=30)
        entry_codigo.grid(row=0, column=1, pady=6)

        tk.Label(frm, text="Nombre:", bg=self.color_fondo).grid(row=1, column=0, sticky="e", pady=6)
        entry_nombre = tk.Entry(frm, width=30)
        entry_nombre.grid(row=1, column=1, pady=6)

        tk.Label(frm, text="Cantidad:", bg=self.color_fondo).grid(row=2, column=0, sticky="e", pady=6)
        entry_cantidad = tk.Entry(frm, width=30)
        entry_cantidad.grid(row=2, column=1, pady=6)

        tk.Label(frm, text="Precio ($):", bg=self.color_fondo).grid(row=3, column=0, sticky="e", pady=6)
        entry_precio = tk.Entry(frm, width=30)
        entry_precio.grid(row=3, column=1, pady=6)

        tk.Label(frm, text="Tipo:", bg=self.color_fondo).grid(row=4, column=0, sticky="e", pady=6)
        combo_tipo = ttk.Combobox(frm, values=["Con Alcohol", "Sin Alcohol"], state="readonly", width=28)
        combo_tipo.grid(row=4, column=1, pady=6)
        combo_tipo.current(0)

        # Botones
        def on_agregar():
            codigo = entry_codigo.get().strip()
            nombre = entry_nombre.get().strip()
            cantidad = entry_cantidad.get().strip()
            precio = entry_precio.get().strip()
            tipo = combo_tipo.get().strip()

            if not (codigo and nombre and cantidad and precio and tipo):
                messagebox.showwarning("Atención", "Complete todos los campos", parent=win)
                return
            try:
                cantidad_i = int(cantidad)
                precio_f = float(precio)
            except ValueError:
                messagebox.showerror("Error", "Cantidad y precio deben ser numéricos", parent=win)
                return

            try:
                self.cursor.execute("INSERT INTO bebidas VALUES (?,?,?,?,?)",
                                    (codigo, nombre, cantidad_i, precio_f, tipo))
                self.conn.commit()
                messagebox.showinfo("Éxito", "Producto agregado correctamente", parent=win)
                # limpiar campos
                entry_codigo.delete(0, tk.END)
                entry_nombre.delete(0, tk.END)
                entry_cantidad.delete(0, tk.END)
                entry_precio.delete(0, tk.END)
                combo_tipo.current(0)
                entry_codigo.focus_set()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "El código ya existe", parent=win)

        btn_guardar = tk.Button(frm, text="Guardar producto", bg="#27AE60", fg="white", width=20, command=on_agregar)
        btn_guardar.grid(row=5, column=0, columnspan=2, pady=12)

        tk.Button(frm, text="Volver", bg="#A93226", fg="white", width=12, command=win.destroy).grid(row=6, column=0, columnspan=2, pady=4)

    # ----------------- VENTANA BUSCAR (también sirve para editar/eliminar) -----------------
    def abrir_ventana_buscar(self):
        win = tk.Toplevel(self.root)
        win.title("Buscar / Editar Productos")
        win.geometry("880x520")
        win.configure(bg=self.color_principal)

        try:
            win.iconbitmap(os.path.join(IMG_PATH, "buscar.ico"))
        except Exception:
            pass

        tk.Label(win, text="Buscar Productos", font=("Arial", 14, "bold"), bg=self.color_principal, fg=self.color_violeta).pack(pady=8, anchor="w", padx=12)

        frm_top = tk.Frame(win, bg=self.color_principal)
        frm_top.pack(fill="x", padx=12)

        combo_criterio = ttk.Combobox(frm_top, values=["Código", "Nombre"], state="readonly", width=12)
        combo_criterio.pack(side="left", padx=(0, 8))
        combo_criterio.current(0)

        entry_buscar = tk.Entry(frm_top, width=40)
        entry_buscar.pack(side="left", padx=(0, 8))

        def on_buscar():
            criterio = combo_criterio.get().lower()
            valor = entry_buscar.get().strip()
            for r in tree.get_children():
                tree.delete(r)
            if not valor:
                messagebox.showwarning("Atención", "Ingrese un valor para buscar", parent=win)
                return
            if criterio in ("codigo", "código"):
                self.cursor.execute("SELECT * FROM bebidas WHERE codigo = ?", (valor,))
            else:
                self.cursor.execute("SELECT * FROM bebidas WHERE nombre LIKE ?", (f"%{valor}%",))
            resultados = self.cursor.fetchall()
            if resultados:
                for row in resultados:
                    tree.insert("", tk.END, values=row)
            else:
                messagebox.showinfo("Sin resultados", "No se encontraron productos", parent=win)

        tk.Button(frm_top, text="Buscar", bg="#CC5B86", fg="white", command=on_buscar).pack(side="left", padx=(0, 8))

        # Tabla resultados
        frame_tabla = tk.Frame(win, bg=self.color_principal)
        frame_tabla.pack(fill="both", expand=True, padx=12, pady=8)

        scrollbar_y = tk.Scrollbar(frame_tabla, orient="vertical")
        scrollbar_y.pack(side="right", fill="y")

        tree = ttk.Treeview(
            frame_tabla,
            columns=("codigo", "nombre", "cantidad", "precio", "tipo"),
            show="headings",
            yscrollcommand=scrollbar_y.set
        )
        tree.pack(fill="both", expand=True)
        scrollbar_y.config(command=tree.yview)

        for col, text in zip(("codigo", "nombre", "cantidad", "precio", "tipo"), ("Código", "Nombre", "Cantidad", "Precio ($)", "Tipo")):
            tree.heading(col, text=text)
            tree.column(col, anchor="center")

        # Buttons Edit / Delete / Close
        frm_actions = tk.Frame(win, bg=self.color_principal)
        frm_actions.pack(pady=8)

        def abrir_editar_seleccion():
            seleccionado = tree.focus()
            if not seleccionado:
                messagebox.showwarning("Atención", "Seleccione un producto", parent=win)
                return
            valores = tree.item(seleccionado, "values")
            self._abrir_dialog_editar(valores, parent=win)
            # actualizar tabla luego de editar
            for r in tree.get_children():
                tree.delete(r)

        def eliminar_seleccion():
            seleccionado = tree.focus()
            if not seleccionado:
                messagebox.showwarning("Atención", "Seleccione un producto", parent=win)
                return
            valores = tree.item(seleccionado, "values")
            codigo = valores[0]
            if messagebox.askyesno("Confirmar", f"¿Eliminar {valores[1]} (codigo {codigo})?", parent=win):
                self.cursor.execute("DELETE FROM bebidas WHERE codigo=?", (codigo,))
                self.conn.commit()
                messagebox.showinfo("Eliminado", "Producto eliminado", parent=win)
                for r in tree.get_children():
                    tree.delete(r)

        tk.Button(frm_actions, text="Editar seleccionado", bg="#5DADE2", fg="white", command=abrir_editar_seleccion).pack(side="left", padx=8)
        tk.Button(frm_actions, text="Eliminar seleccionado", bg="#E74C3C", fg="white", command=eliminar_seleccion).pack(side="left", padx=8)
        tk.Button(frm_actions, text="Cerrar", bg="#A93226", fg="white", command=win.destroy).pack(side="left", padx=8)

    # ----------------- DIALOGO EDITAR (emergente) -----------------
    def _abrir_dialog_editar(self, valores, parent=None):
        """
        valores: tuple (codigo, nombre, cantidad, precio, tipo)
        Mostramos ventana para:
          - Modificar nombre / codigo
          - Modificar cantidad: ingresás un delta (+ o -)
          - Mostrar precio anterior y permitir ingresar nuevo precio
          - Modificar tipo
        """
        codigo, nombre, cantidad_actual, precio_actual, tipo = valores
        cantidad_actual = int(cantidad_actual)
        precio_actual = float(precio_actual)

        win = tk.Toplevel(parent or self.root)
        win.title("Editar Producto")
        win.geometry("420x380")
        win.configure(bg=self.color_fondo)
        win.resizable(False, False)

        try:
            win.iconbitmap(os.path.join(IMG_PATH, "editar.ico"))
        except Exception:
            pass

        tk.Label(win, text="Editar Producto", font=("Arial", 14, "bold"), bg=self.color_fondo, fg=self.color_violeta).pack(pady=8)

        frm = tk.Frame(win, bg=self.color_fondo, padx=12, pady=6)
        frm.pack(fill="both", expand=True)

        tk.Label(frm, text="Código:", bg=self.color_fondo).grid(row=0, column=0, sticky="e", pady=6)
        entry_codigo = tk.Entry(frm, width=30)
        entry_codigo.grid(row=0, column=1, pady=6)
        entry_codigo.insert(0, codigo)

        tk.Label(frm, text="Nombre:", bg=self.color_fondo).grid(row=1, column=0, sticky="e", pady=6)
        entry_nombre = tk.Entry(frm, width=30)
        entry_nombre.grid(row=1, column=1, pady=6)
        entry_nombre.insert(0, nombre)

        # Cantidad actual y delta
        tk.Label(frm, text=f"Cantidad actual: {cantidad_actual}", bg=self.color_fondo, fg="blue").grid(row=2, column=0, columnspan=2, sticky="w")
        tk.Label(frm, text="Modificar cantidad (+/-):", bg=self.color_fondo).grid(row=3, column=0, sticky="e", pady=6)
        entry_delta = tk.Entry(frm, width=30)
        entry_delta.grid(row=3, column=1, pady=6)
        entry_delta.insert(0, "0")

        # Precio anterior y nuevo
        tk.Label(frm, text=f"Precio anterior: ${precio_actual:.2f}", bg=self.color_fondo, fg="blue").grid(row=4, column=0, columnspan=2, sticky="w")
        tk.Label(frm, text="Nuevo precio ($):", bg=self.color_fondo).grid(row=5, column=0, sticky="e", pady=6)
        entry_precio = tk.Entry(frm, width=30)
        entry_precio.grid(row=5, column=1, pady=6)
        entry_precio.insert(0, f"{precio_actual:.2f}")

        tk.Label(frm, text="Tipo:", bg=self.color_fondo).grid(row=6, column=0, sticky="e", pady=6)
        combo_tipo = ttk.Combobox(frm, values=["Con Alcohol", "Sin Alcohol"], state="readonly", width=28)
        combo_tipo.grid(row=6, column=1, pady=6)
        combo_tipo.set(tipo)

        def on_actualizar():
            nuevo_codigo = entry_codigo.get().strip()
            nuevo_nombre = entry_nombre.get().strip()
            delta = entry_delta.get().strip()
            nuevo_precio_txt = entry_precio.get().strip()
            nuevo_tipo = combo_tipo.get().strip()

            if not (nuevo_codigo and nuevo_nombre and nuevo_precio_txt and nuevo_tipo):
                messagebox.showwarning("Atención", "Complete todos los campos", parent=win)
                return
            try:
                delta_i = int(delta)
            except ValueError:
                messagebox.showerror("Error", "La modificación de cantidad debe ser un entero (+/-)", parent=win)
                return
            try:
                nuevo_precio = float(nuevo_precio_txt)
            except ValueError:
                messagebox.showerror("Error", "Precio inválido", parent=win)
                return

            nueva_cantidad_total = cantidad_actual + delta_i
            if nueva_cantidad_total < 0:
                messagebox.showerror("Error", "La cantidad resultante no puede ser negativa", parent=win)
                return

            try:
                self.cursor.execute(
                    "UPDATE bebidas SET codigo=?, nombre=?, cantidad=?, precio=?, tipo=? WHERE codigo=?",
                    (nuevo_codigo, nuevo_nombre, nueva_cantidad_total, nuevo_precio, nuevo_tipo, codigo)
                )
                self.conn.commit()
                messagebox.showinfo("Éxito", f"Producto actualizado: {nuevo_nombre}\nCantidad: {nueva_cantidad_total}", parent=win)
                win.destroy()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "El código nuevo ya existe. Elegí otro.", parent=win)
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo actualizar.\n{str(e)}", parent=win)

        tk.Button(frm, text="ACTUALIZAR", bg="black", fg="white", command=on_actualizar).grid(row=7, column=0, columnspan=2, pady=10)
        tk.Button(frm, text="Cancelar", bg="#A93226", fg="white", command=win.destroy).grid(row=8, column=0, columnspan=2, pady=4)

    # ----------------- VENTANA STOCK RESUMIDO -----------------
    def abrir_ventana_stock(self):
        win = tk.Toplevel(self.root)
        win.title("Stock Resumido")
        win.geometry("620x480")
        win.configure(bg=self.color_principal)
        try:
            win.iconbitmap(os.path.join(IMG_PATH, "stock.ico"))
        except Exception:
            pass

        tk.Label(
            win,
            text="Stock Resumido de Bebidas",
            font=("Arial", 14, "bold"),
            bg=self.color_principal,
            fg=self.color_violeta
        ).pack(pady=10)

        frame_tabla = tk.Frame(win, bg=self.color_principal)
        frame_tabla.pack(fill="both", expand=True, padx=12, pady=6)

        scrollbar_y = tk.Scrollbar(frame_tabla, orient="vertical")
        scrollbar_y.pack(side="right", fill="y")

        tree_stock = ttk.Treeview(
            frame_tabla,
            columns=("codigo", "nombre", "cantidad", "stock_minimo"),
            show="headings",
            yscrollcommand=scrollbar_y.set
        )
        tree_stock.pack(fill="both", expand=True)
        scrollbar_y.config(command=tree_stock.yview)

        #Encabezados
        tree_stock.heading("codigo", text="Código")
        tree_stock.heading("nombre", text="Nombre")
        tree_stock.heading("cantidad", text="Cantidad")
        tree_stock.heading("stock_minimo", text="Stock mínimo")

        #Ancho de columnas
        tree_stock.column("codigo", width=80, anchor="center")
        tree_stock.column("nombre", width=260, anchor="center")
        tree_stock.column("cantidad", width=100, anchor="center")
        tree_stock.column("stock_minimo", width=120, anchor="center")

        # Tags de color
        tree_stock.tag_configure("rojo", background="#F1948A", foreground="black")
        tree_stock.tag_configure("amarillo", background="#F7DC6F", foreground="black")
        tree_stock.tag_configure("normal", background="white", foreground="black")

        #Cargar datos
        self.cursor.execute("SELECT codigo, nombre, cantidad FROM bebidas ORDER BY nombre ASC")
        for codigo, nombre, cantidad in self.cursor.fetchall():
            tag = "normal"
            if cantidad <= STOCK_MINIMO:
                tag = "rojo"
            elif cantidad in (STOCK_MINIMO + 1, STOCK_MINIMO + 2):
                tag = "amarillo"

            tree_stock.insert(
                "",
                tk.END,
                values=(codigo, nombre, cantidad, STOCK_MINIMO),
                tags=(tag,)
            )

        tk.Button(win, text="Volver", bg="#A93226", fg="white", command=win.destroy).pack(pady=8)


    def mostrar_ayuda(self):
        # Mostrar ventana de ayuda con la línea de autores en negrita
        win = tk.Toplevel(self.root)
        win.title("Ayuda")
        win.geometry("500x300")
        win.resizable(False, False)

        # Intentar cargar icono específico para la ventana de ayuda
        try:
            win.iconbitmap("./img/Ayuda-ico.ico")
        except Exception:
            try:
                win.iconbitmap("./img/stock.ico")
            except Exception:
                pass

        # Frame del texto
        txt_frame = tk.Frame(win, bg="white")
        txt_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Título en negrita
        lbl_titulo = tk.Label(
            txt_frame,
            text="Sistema de control de stock de bebidas",
            font=("Arial", 12, "bold"),
            bg="white"
        )
        lbl_titulo.pack(anchor="nw", pady=(0, 8))

        # Texto informativo
        info = (
            "- Puede clasificar las bebidas en Con Alcohol o Sin Alcohol.\n"
            "- Use 'Productos' para gestionar el inventario.\n"
            "- Puede agregar, editar o eliminar bebidas.\n"
            "- Los cambios se guardan automáticamente en la base de datos.\n"
        )

        lbl_info = tk.Label(txt_frame, text=info, justify="left", bg="white")
        lbl_info.pack(anchor="nw")

        # Línea de autores en negrita
        lbl_autores = tk.Label(
            txt_frame,
            text="Desarrollado por Agustina Guantay, Rebeca Condori y Jimena Moya.",
            font=("Arial", 10, "bold"),
            bg="white"
        )
        lbl_autores.pack(anchor="nw", pady=(7, 0))

        # Cargar y mostrar el logo
        try:
            img_logo = Image.open("./img/logo sistema-02.jpg")
            img_logo.thumbnail((180, 80))
            win.logo_help_img = ImageTk.PhotoImage(img_logo)
            lbl_logo = tk.Label(txt_frame, image=win.logo_help_img, bg="white")
            lbl_logo.pack(pady=(8, 4))
        except Exception:
            pass

        # Botón de cierre
        tk.Button(win, text="Cerrar", command=win.destroy, bg="#CC4738", fg="white").pack(pady=10)

    

    # ----------------- VENTANA VENTA -----------------
    def registrar_venta(self):
        win = tk.Toplevel(self.root)
        win.title("Registrar Venta")
        win.geometry("420x300")
        win.configure(bg=self.color_fondo)
        try:
            win.iconbitmap(os.path.join(IMG_PATH, "stock.ico"))
        except Exception:
            pass

        tk.Label(win, text="Registrar Venta", font=("Arial", 14, "bold"), bg=self.color_fondo, fg=self.color_violeta).pack(pady=8)

        frm = tk.Frame(win, bg=self.color_fondo, padx=12, pady=6)
        frm.pack(fill="both", expand=True)

        tk.Label(frm, text="Código del producto:", bg=self.color_fondo).grid(row=0, column=0, sticky="e", pady=6)
        entry_codigo = tk.Entry(frm, width=30)
        entry_codigo.grid(row=0, column=1, pady=6)

        tk.Label(frm, text="Cantidad vendida:", bg=self.color_fondo).grid(row=1, column=0, sticky="e", pady=6)
        entry_cantidad = tk.Entry(frm, width=30)
        entry_cantidad.grid(row=1, column=1, pady=6)

        def procesar_venta():
            codigo = entry_codigo.get().strip()
            cantidad = entry_cantidad.get().strip()
            if not (codigo and cantidad):
                messagebox.showwarning("Atención", "Complete todos los campos", parent=win)
                return
            try:
                cantidad = int(cantidad)
                if cantidad <= 0:
                    messagebox.showwarning("Atención", "La cantidad debe ser mayor que cero", parent=win)
                    return
            except ValueError:
                messagebox.showerror("Error", "Ingrese una cantidad válida", parent=win)
                return

            self.cursor.execute("SELECT cantidad, nombre FROM bebidas WHERE codigo=?", (codigo,))
            resultado = self.cursor.fetchone()
            if not resultado:
                messagebox.showerror("Error", "El código ingresado no existe", parent=win)
                return
            stock_actual, nombre = resultado
            if cantidad > stock_actual:
                messagebox.showerror("Error", "No hay suficiente stock disponible", parent=win)
                return
            nuevo_stock = stock_actual - cantidad
            self.cursor.execute("UPDATE bebidas SET cantidad=? WHERE codigo=?", (nuevo_stock, codigo))
            self.conn.commit()
            messagebox.showinfo("Venta registrada", f"Se vendieron {cantidad} unidades de '{nombre}'.\nStock restante: {nuevo_stock}", parent=win)
            win.destroy()

        tk.Button(frm, text="Registrar Venta", bg="#E74C3C", fg="white", command=procesar_venta).grid(row=2, column=0, columnspan=2, pady=10)
        tk.Button(frm, text="Cancelar", bg="#A93226", fg="white", command=win.destroy).grid(row=3, column=0, columnspan=2, pady=4)

    # ----------------- FIN -----------------
    def cerrar(self):
        try:
            self.conn.close()
        except:
            pass
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = StockBebidas(root)
    root.protocol("WM_DELETE_WINDOW", app.cerrar)
    root.mainloop()
