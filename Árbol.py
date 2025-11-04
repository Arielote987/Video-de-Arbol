import tkinter as tk
from tkinter import messagebox, scrolledtext, simpledialog


class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None



class ArbolBinarioBusqueda:
    def __init__(self):
        self.raiz = None

    def es_vacio(self):
        return self.raiz is None

    def insertar(self, valor):
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            self._insertar_recursivo(self.raiz, valor)

    def _insertar_recursivo(self, nodo, valor):
        if valor < nodo.valor:
            if nodo.izquierda is None:
                nodo.izquierda = Nodo(valor)
            else:
                self._insertar_recursivo(nodo.izquierda, valor)
        elif valor > nodo.valor:
            if nodo.derecha is None:
                nodo.derecha = Nodo(valor)
            else:
                self._insertar_recursivo(nodo.derecha, valor)

    def buscar(self, valor):
        return self._buscar_recursivo(self.raiz, valor)

    def _buscar_recursivo(self, nodo, valor):
        if nodo is None:
            return False
        if nodo.valor == valor:
            return True
        elif valor < nodo.valor:
            return self._buscar_recursivo(nodo.izquierda, valor)
        else:
            return self._buscar_recursivo(nodo.derecha, valor)

    def preorden(self):
        resultado = []
        self._preorden_recursivo(self.raiz, resultado)
        return " -> ".join(map(str, resultado))

    def _preorden_recursivo(self, nodo, resultado):
        if nodo:
            resultado.append(nodo.valor)
            self._preorden_recursivo(nodo.izquierda, resultado)
            self._preorden_recursivo(nodo.derecha, resultado)

    def inorden(self):
        resultado = []
        self._inorden_recursivo(self.raiz, resultado)
        return " -> ".join(map(str, resultado))

    def _inorden_recursivo(self, nodo, resultado):
        if nodo:
            self._inorden_recursivo(nodo.izquierda, resultado)
            resultado.append(nodo.valor)
            self._inorden_recursivo(nodo.derecha, resultado)

    def postorden(self):
        resultado = []
        self._postorden_recursivo(self.raiz, resultado)
        return " -> ".join(map(str, resultado))

    def _postorden_recursivo(self, nodo, resultado):
        if nodo:
            self._postorden_recursivo(nodo.izquierda, resultado)
            self._postorden_recursivo(nodo.derecha, resultado)
            resultado.append(nodo.valor)

    def recorrer_niveles(self):
        if self.raiz is None:
            return "El árbol está vacío."
        resultado = []
        cola = [self.raiz]
        while cola:
            nodo = cola.pop(0)
            resultado.append(nodo.valor)
            if nodo.izquierda:
                cola.append(nodo.izquierda)
            if nodo.derecha:
                cola.append(nodo.derecha)
        return " -> ".join(map(str, resultado))

    def altura(self):
        return self._altura_recursiva(self.raiz) - 1

    def _altura_recursiva(self, nodo):
        if nodo is None:
            return 0
        return 1 + max(self._altura_recursiva(nodo.izquierda), self._altura_recursiva(nodo.derecha))

    def cantidad_hojas(self):
        return self._cantidad_hojas_recursiva(self.raiz)

    def _cantidad_hojas_recursiva(self, nodo):
        if nodo is None:
            return 0
        if nodo.izquierda is None and nodo.derecha is None:
            return 1
        return self._cantidad_hojas_recursiva(nodo.izquierda) + self._cantidad_hojas_recursiva(nodo.derecha)

    def cantidad_nodos(self):
        return self._cantidad_nodos_recursiva(self.raiz)

    def _cantidad_nodos_recursiva(self, nodo):
        if nodo is None:
            return 0
        return 1 + self._cantidad_nodos_recursiva(nodo.izquierda) + self._cantidad_nodos_recursiva(nodo.derecha)

    def mostrar_acostado(self):
        output = []
        self._mostrar_acostado_recursivo(self.raiz, 0, output)
        if not output:
            return "El árbol está vacío."
        return "\n".join(output)

    def _mostrar_acostado_recursivo(self, nodo, nivel, output):
        if nodo is not None:
            self._mostrar_acostado_recursivo(nodo.derecha, nivel + 1, output)
            output.append("  " * nivel + "-> " + str(nodo.valor))
            self._mostrar_acostado_recursivo(nodo.izquierda, nivel + 1, output)

    def eliminar_arbol(self):
        self.raiz = None
        return "Árbol eliminado."


class InterfazArbol(tk.Tk):
    def __init__(self):
        super().__init__()
        self.arbol = ArbolBinarioBusqueda()
        self.configurar_ventana()
        self.crear_widgets()

    def configurar_ventana(self):
        self.title("🌳 Árbol Binario de Búsqueda Interactivo")
        self.geometry("1100x700")
        self.bg_color = "#E0F7FA"
        self.btn_color = "#00ACC1"
        self.btn_alert_color = "#E53935"
        self.btn_info_color = "#4DD0E1"
        self.txt_color = "#004D40"
        self.font_btn = ("Arial", 10, "bold")
        self.font_title = ("Arial", 14, "bold")
        self.configure(bg=self.bg_color)

    def crear_widgets(self):
        main_frame = tk.Frame(self, bg=self.bg_color)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        
        input_frame = tk.LabelFrame(main_frame, text=" [1] Insertar Elemento ", bg=self.bg_color, fg=self.txt_color, font=self.font_title)
        input_frame.pack(pady=5, fill="x", padx=5)
        tk.Label(input_frame, text="Valor:", bg=self.bg_color, fg=self.txt_color, font=self.font_btn).pack(side="left", padx=5)
        self.valor_entry = tk.Entry(input_frame, width=15, font=self.font_btn)
        self.valor_entry.pack(side="left", padx=5)
        tk.Button(input_frame, text="Insertar", command=self.insertar_elemento,
                  bg=self.btn_color, fg="white", font=self.font_btn).pack(side="left", padx=10)

        # Panel de botones con scrollbar
        buttons_canvas = tk.Canvas(main_frame, bg=self.bg_color, highlightthickness=0, width=350)
        buttons_canvas.pack(side="left", fill="y", padx=5, pady=5)
        scrollbar = tk.Scrollbar(main_frame, orient="vertical", command=buttons_canvas.yview)
        scrollbar.pack(side="left", fill="y")
        buttons_canvas.configure(yscrollcommand=scrollbar.set)
        self.buttons_frame = tk.Frame(buttons_canvas, bg=self.bg_color)
        buttons_canvas.create_window((0, 0), window=self.buttons_frame, anchor="nw")
        self.buttons_frame.bind("<Configure>", lambda e: buttons_canvas.config(scrollregion=buttons_canvas.bbox("all")))

        
        self.agregar_boton("[esVacio] ¿Árbol Vacío?", self.es_vacio_cmd, self.btn_info_color)
        self.agregar_boton("[2] Mostrar Árbol Acostado", self.mostrar_acostado_cmd, self.btn_color)
        self.agregar_boton("[3] Graficar Árbol Completo", self.dibujar_arbol, self.btn_color)
        self.agregar_boton("[4] Buscar Elemento", self.buscar_elemento_cmd, self.btn_color)
        self.agregar_boton("[5] Recorrer PreOrden", lambda: self.recorrer_cmd("PreOrden"), self.btn_info_color)
        self.agregar_boton("[6] Recorrer InOrden", lambda: self.recorrer_cmd("InOrden"), self.btn_info_color)
        self.agregar_boton("[7] Recorrer PostOrden", lambda: self.recorrer_cmd("PostOrden"), self.btn_info_color)
        self.agregar_boton("[8] Eliminar Nodo PREDECESOR", lambda: self.eliminar_arbol_cmd(), self.btn_alert_color)
        self.agregar_boton("[9] Eliminar Nodo SUCESOR", lambda: self.eliminar_arbol_cmd(), self.btn_alert_color)
        self.agregar_boton("[10] Recorrer por Niveles", self.recorrer_niveles_cmd, self.btn_info_color)
        self.agregar_boton("[11] Altura del Árbol", self.altura_cmd, self.btn_info_color)
        self.agregar_boton("[12] Cantidad de Hojas", self.cant_hojas_cmd, self.btn_info_color)
        self.agregar_boton("[13] Cantidad de Nodos", self.cant_nodos_cmd, self.btn_info_color)
        self.agregar_boton("[15] Árbol Binario Completo?", self.es_completo_cmd, self.btn_info_color)
        self.agregar_boton("[16] Árbol Binario Lleno?", self.es_lleno_cmd, self.btn_info_color)
        self.agregar_boton("[17] Eliminar TODO el Árbol", self.eliminar_arbol_cmd, "#C62828")

        
        self.canvas = tk.Canvas(main_frame, bg="white", width=700, height=450)
        self.canvas.pack(side="right", padx=10, pady=10)

        
        self.output_text = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, height=10, width=50,
                                                     bg="#FFFFFF", fg="#000000", font=("Courier", 11))
        self.output_text.pack(side="bottom", fill="both", expand=True, padx=5, pady=5)

    def agregar_boton(self, texto, comando, color):
        tk.Button(self.buttons_frame, text=texto, command=comando,
                  bg=color, fg="white", font=self.font_btn,
                  width=35, height=1).pack(pady=2, padx=5)

   
    def dibujar_arbol(self):
        self.canvas.delete("all")
        if self.arbol.raiz:
            self._dibujar_nodo(self.arbol.raiz, 350, 50, 200)

    def _dibujar_nodo(self, nodo, x, y, separacion):
        radio = 20
        if nodo.izquierda:
            x_izq, y_izq = x - separacion, y + 80
            self.canvas.create_line(x, y, x_izq, y_izq, fill="black", width=2)
            self._dibujar_nodo(nodo.izquierda, x_izq, y_izq, separacion / 2)
        if nodo.derecha:
            x_der, y_der = x + separacion, y + 80
            self.canvas.create_line(x, y, x_der, y_der, fill="black", width=2)
            self._dibujar_nodo(nodo.derecha, x_der, y_der, separacion / 2)
        self.canvas.create_oval(x - radio, y - radio, x + radio, y + radio, fill="#4DD0E1", outline="black", width=2)
        self.canvas.create_text(x, y, text=str(nodo.valor), font=("Arial", 10, "bold"))

   
    def insertar_elemento(self):
        try:
            valor = int(self.valor_entry.get())
            if self.arbol.buscar(valor):
                messagebox.showinfo("Duplicado", f"El valor {valor} ya existe en el árbol.")
            else:
                self.arbol.insertar(valor)
                self.mostrar_output("Inserción Exitosa", f"Elemento {valor} insertado.\nÁrbol actual (InOrden): {self.arbol.inorden()}")
                self.dibujar_arbol()
            self.valor_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número entero válido.")

    def mostrar_output(self, titulo, mensaje):
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, f"--- {titulo} ---\n\n{mensaje}")

    def buscar_elemento_cmd(self):
        valor_str = simpledialog.askstring("Buscar", "Valor a buscar:")
        if valor_str:
            try:
                valor = int(valor_str)
                encontrado = self.arbol.buscar(valor)
                msg = f"El valor {valor} {'SÍ' if encontrado else 'NO'} está en el árbol."
                self.mostrar_output("Búsqueda", msg)
            except ValueError:
                messagebox.showerror("Error", "Ingrese un número válido.")

    def recorrer_cmd(self, tipo):
        if self.arbol.es_vacio():
            self.mostrar_output("Error", "El árbol está vacío.")
            return
        if tipo == "PreOrden":
            msg = self.arbol.preorden()
        elif tipo == "InOrden":
            msg = self.arbol.inorden()
        elif tipo == "PostOrden":
            msg = self.arbol.postorden()
        self.mostrar_output(f"Recorrido {tipo}", msg)

    def recorrer_niveles_cmd(self):
        self.mostrar_output("Recorrido por Niveles", self.arbol.recorrer_niveles())

    def altura_cmd(self):
        self.mostrar_output("Altura del Árbol", f"Altura: {self.arbol.altura()}")

    def cant_hojas_cmd(self):
        self.mostrar_output("Cantidad de Hojas", f"Hojas: {self.arbol.cantidad_hojas()}")

    def cant_nodos_cmd(self):
        self.mostrar_output("Cantidad de Nodos", f"Nodos: {self.arbol.cantidad_nodos()}")

    def es_vacio_cmd(self):
        vacio = self.arbol.es_vacio()
        self.mostrar_output("¿Es Vacío?", "Sí" if vacio else "No")

    def es_completo_cmd(self):
        self.mostrar_output("¿Completo?", "Esta función no está implementada en la versión visual.")

    def es_lleno_cmd(self):
        self.mostrar_output("¿Lleno?", "Esta función no está implementada en la versión visual.")

    def mostrar_acostado_cmd(self):
        self.mostrar_output("Árbol Acostado", self.arbol.mostrar_acostado())

    def eliminar_arbol_cmd(self):
        if messagebox.askyesno("Confirmar", "¿Deseas eliminar todo el árbol?"):
            self.arbol.eliminar_arbol()
            self.canvas.delete("all")
            self.mostrar_output("Eliminar Árbol", "Árbol eliminado exitosamente.")


if __name__ == "__main__":
    app = InterfazArbol()
    app.mainloop()
