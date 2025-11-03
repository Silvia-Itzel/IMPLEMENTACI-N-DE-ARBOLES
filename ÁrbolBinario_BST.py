import tkinter as tk
from tkinter import messagebox
from collections import deque 

# --------------------------------------------------------
# 1. CLASES DEL ÁRBOL BINARIO DE BÚSQUEDA
# --------------------------------------------------------
class Nodo:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class ArbolBinarioBusqueda:
    def __init__(self):
        self.root = None

    # --- [1] Insertar ---
    def insertar(self, data):
        self.root = self._insertar_recursivo(self.root, data)

    def _insertar_recursivo(self, nodo, data):
        if nodo is None: return Nodo(data)
        if data == nodo.data: return nodo 
        if data < nodo.data:
            nodo.left = self._insertar_recursivo(nodo.left, data)
        else:
            nodo.right = self._insertar_recursivo(nodo.right, data)
        return nodo

    # --- [8] y [9] Eliminar ---
    def _get_min_nodo(self, nodo):
        actual = nodo
        while actual.left is not None: actual = actual.left
        return actual

    def _get_max_nodo(self, nodo):
        actual = nodo
        while actual.right is not None: actual = actual.right
        return actual

    def eliminar(self, data, estrategia="sucesor"):
        self.root = self._eliminar_recursivo(self.root, data, estrategia)

    def _eliminar_recursivo(self, nodo, data, estrategia):
        if nodo is None: return None 
        if data < nodo.data:
            nodo.left = self._eliminar_recursivo(nodo.left, data, estrategia)
        elif data > nodo.data:
            nodo.right = self._eliminar_recursivo(nodo.right, data, estrategia)
        else:
            if nodo.left is None: return nodo.right
            if nodo.right is None: return nodo.left
            if estrategia == "predecesor":
                temp = self._get_max_nodo(nodo.left)
                nodo.data = temp.data
                nodo.left = self._eliminar_recursivo(nodo.left, temp.data, estrategia)
            else:
                temp = self._get_min_nodo(nodo.right)
                nodo.data = temp.data
                nodo.right = self._eliminar_recursivo(nodo.right, temp.data, estrategia)
        return nodo

    # --- [17] Eliminar Árbol ---
    def eliminar_arbol(self):
        self.root = None

    # --- [5, 6, 7] Recorridos ---
    def recorrer_preorden(self):
        resultado = []
        self._recorrer_preorden(self.root, resultado)
        return resultado
    def _recorrer_preorden(self, nodo, resultado):
        if nodo:
            resultado.append(nodo.data)
            self._recorrer_preorden(nodo.left, resultado)
            self._recorrer_preorden(nodo.right, resultado)

    def recorrer_inorden(self):
        resultado = []
        self._recorrer_inorden(self.root, resultado)
        return resultado
    def _recorrer_inorden(self, nodo, resultado):
        if nodo:
            self._recorrer_inorden(nodo.left, resultado)
            resultado.append(nodo.data)
            self._recorrer_inorden(nodo.right, resultado)

    def recorrer_postorden(self):
        resultado = []
        self._recorrer_postorden(self.root, resultado)
        return resultado
    def _recorrer_postorden(self, nodo, resultado):
        if nodo:
            self._recorrer_postorden(nodo.left, resultado)
            self._recorrer_postorden(nodo.right, resultado)
            resultado.append(nodo.data)

    # --- [11] Altura ---
    def get_altura(self):
        return self._get_altura_recursiva(self.root)
    def _get_altura_recursiva(self, nodo):
        if nodo is None:
            return -1
        return 1 + max(self._get_altura_recursiva(nodo.left),
                       self._get_altura_recursiva(nodo.right))

    # --- [13] Cantidad de nodos ---
    def get_cantidad_nodos(self):
        return self._get_cantidad_nodos_recursivo(self.root)
    def _get_cantidad_nodos_recursivo(self, nodo):
        if nodo is None:
            return 0
        return 1 + self._get_cantidad_nodos_recursivo(nodo.left) + \
               self._get_cantidad_nodos_recursivo(nodo.right)

    # --- Grado ---
    def get_grado_arbol(self):
        return self._get_grado_recursivo(self.root)
    def _get_grado_recursivo(self, nodo):
        if nodo is None: return 0
        grado_actual = (1 if nodo.left else 0) + (1 if nodo.right else 0)
        return max(grado_actual, 
                   self._get_grado_recursivo(nodo.left),
                   self._get_grado_recursivo(nodo.right))

    # --- [15] Completo ---
    def es_completo(self):
        if not self.root: return True
        cola = deque([self.root])
        bandera = False
        while cola:
            nodo = cola.popleft()
            if nodo is None:
                bandera = True
            else:
                if bandera: return False
                cola.append(nodo.left)
                cola.append(nodo.right)
        return True

    # --- [16] Lleno ---
    def es_lleno(self):
        return self._es_lleno_recursivo(self.root)
    def _es_lleno_recursivo(self, nodo):
        if nodo is None: return True
        if nodo.left is None and nodo.right is None: return True
        if nodo.left and nodo.right:
            return self._es_lleno_recursivo(nodo.left) and self._es_lleno_recursivo(nodo.right)
        return False

# --------------------------------------------------------
# 2. INTERFAZ GRÁFICA ROSITA PASTEL 🌸
# --------------------------------------------------------
class AppVisualizadorArbol:
    def __init__(self, root):
        self.root = root
        self.root.title("🌸 Árbol Binario de Búsqueda 🌸")
        self.root.geometry("1000x800")
        self.root.configure(bg="#fde2e4")

        self.arbol = ArbolBinarioBusqueda()

        # --- FRAME PRINCIPAL ---
        estilo_btn = {"font": ("Consolas", 11, "bold"), "bg": "#f4acb7", "fg": "#3e3e3e", "activebackground": "#ffcad4"}

        # Controles
        self.control_frame = tk.Frame(root, pady=10, bg="#fde2e4")
        self.control_frame.pack(side=tk.TOP, fill=tk.X)
        tk.Label(self.control_frame, text="Valor:", bg="#fde2e4", fg="#3e3e3e", font=("Consolas", 12, "bold")).pack(side=tk.LEFT, padx=5)
        self.entry_valor = tk.Entry(self.control_frame, width=10, bg="#fff0f3", fg="#3e3e3e", font=("Consolas", 12))
        self.entry_valor.pack(side=tk.LEFT, padx=5)

        self.btn_insertar = tk.Button(self.control_frame, text="[1] Insertar", command=self.insertar_nodo, **estilo_btn)
        self.btn_insertar.pack(side=tk.LEFT, padx=5)
        self.btn_elim_pre = tk.Button(self.control_frame, text="[8] Eliminar Predecesor", command=self.eliminar_predecesor, **estilo_btn)
        self.btn_elim_pre.pack(side=tk.LEFT, padx=5)
        self.btn_elim_suc = tk.Button(self.control_frame, text="[9] Eliminar Sucesor", command=self.eliminar_sucesor, **estilo_btn)
        self.btn_elim_suc.pack(side=tk.LEFT, padx=5)
        self.btn_eliminar_todo = tk.Button(self.control_frame, text="[17] Eliminar Árbol", command=self.eliminar_arbol_completo, bg="#ffb5a7", fg="white")
        self.btn_eliminar_todo.pack(side=tk.LEFT, padx=15)

        # Recorridos
        self.recorrido_frame = tk.Frame(root, pady=5, bg="#fde2e4")
        self.recorrido_frame.pack(side=tk.TOP, fill=tk.X)
        for texto, cmd in [("[5] PreOrden", self.mostrar_preorden), ("[6] InOrden", self.mostrar_inorden), ("[7] PostOrden", self.mostrar_postorden)]:
            tk.Button(self.recorrido_frame, text=texto, command=cmd, **estilo_btn).pack(side=tk.LEFT, padx=10)

        # Información
        self.info_frame = tk.Frame(root, pady=5, bg="#fde2e4")
        self.info_frame.pack(side=tk.TOP, fill=tk.X)
        for texto, cmd in [("[11] Altura", self.mostrar_altura), ("[13] Total Nodos", self.mostrar_total_nodos), 
                           ("Grado", self.mostrar_grado), ("[15] Es Completo", self.mostrar_es_completo), 
                           ("[16] Es Lleno", self.mostrar_es_lleno)]:
            tk.Button(self.info_frame, text=texto, command=cmd, **estilo_btn).pack(side=tk.LEFT, padx=10)

        # Canvas
        self.canvas = tk.Canvas(root, bg="#fff0f3", highlightbackground="#ffcad4")
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

    # --------------------------------------------------------
    # FUNCIONES DE LOS BOTONES
    # --------------------------------------------------------
    def _get_valor(self):
        try:
            return int(self.entry_valor.get())
        except ValueError:
            messagebox.showerror("Error", "Por favor, introduce un número entero.")
            return None

    def insertar_nodo(self):
        val = self._get_valor()
        if val is not None:
            self.arbol.insertar(val)
            self.entry_valor.delete(0, tk.END)
            self.dibujar_arbol()

    def eliminar_predecesor(self):
        val = self._get_valor()
        if val is not None:
            self.arbol.eliminar(val, "predecesor")
            self.entry_valor.delete(0, tk.END)
            self.dibujar_arbol()

    def eliminar_sucesor(self):
        val = self._get_valor()
        if val is not None:
            self.arbol.eliminar(val, "sucesor")
            self.entry_valor.delete(0, tk.END)
            self.dibujar_arbol()

    def eliminar_arbol_completo(self):
        if messagebox.askyesno("Confirmar", "¿Deseas eliminar el árbol completo?"):
            self.arbol.eliminar_arbol()
            self.dibujar_arbol()

    def mostrar_preorden(self): messagebox.showinfo("PreOrden", " -> ".join(map(str, self.arbol.recorrer_preorden())) or "(Vacío)")
    def mostrar_inorden(self): messagebox.showinfo("InOrden", " -> ".join(map(str, self.arbol.recorrer_inorden())) or "(Vacío)")
    def mostrar_postorden(self): messagebox.showinfo("PostOrden", " -> ".join(map(str, self.arbol.recorrer_postorden())) or "(Vacío)")

    def mostrar_altura(self): messagebox.showinfo("Altura", f"Altura: {self.arbol.get_altura()}")
    def mostrar_total_nodos(self): messagebox.showinfo("Total Nodos", f"Nodos totales: {self.arbol.get_cantidad_nodos()}")
    def mostrar_grado(self): messagebox.showinfo("Grado", f"Grado del árbol: {self.arbol.get_grado_arbol()}")
    def mostrar_es_completo(self): messagebox.showinfo("¿Es completo?", f"{self.arbol.es_completo()}")
    def mostrar_es_lleno(self): messagebox.showinfo("¿Es lleno?", f"{self.arbol.es_lleno()}")

    # --------------------------------------------------------
    # DIBUJAR EL ÁRBOL EN EL CANVAS 🌸
    # --------------------------------------------------------
    def dibujar_arbol(self):
        self.canvas.delete("all")
        if not self.arbol.root: return
        self._dibujar_nodo(self.arbol.root, 500, 50, 250, 80)

    def _dibujar_nodo(self, nodo, x, y, dx, dy):
        if not nodo: return
        r = 20
        self.canvas.create_oval(x-r, y-r, x+r, y+r, fill="#ffb5a7", outline="white", width=2)
        self.canvas.create_text(x, y, text=str(nodo.data), fill="#3e3e3e", font=("Consolas", 11, "bold"))

        if nodo.left:
            self.canvas.create_line(x, y+r, x-dx, y+dy-r, fill="#f4acb7", width=2)
            self._dibujar_nodo(nodo.left, x-dx, y+dy, dx/2, dy)
        if nodo.right:
            self.canvas.create_line(x, y+r, x+dx, y+dy-r, fill="#f4acb7", width=2)
            self._dibujar_nodo(nodo.right, x+dx, y+dy, dx/2, dy)

# --------------------------------------------------------
# 3. EJECUCIÓN
# --------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = AppVisualizadorArbol(root)
    root.mainloop()
