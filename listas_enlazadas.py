# ==========================================
# 1. DEFINICIÓN DE CLASES
# ==========================================

class Nodo:
    def __init__(self, numero):
        self.numero = numero
        self.siguiente = None


class ListasEnlazadas:
    def __init__(self):
        self.cabeza = None

    def Insertar_Nodo_Al_Inicio(self, numero):
        nuevo_nodo = Nodo(numero)
        if self.cabeza is None:
            self.cabeza = nuevo_nodo
            return
        nuevo_nodo.siguiente = self.cabeza
        self.cabeza = nuevo_nodo

    def Insertar_Nodo_al_Final(self, numero):
        nuevo_nodo = Nodo(numero)
        if self.cabeza is None:
            self.cabeza = nuevo_nodo
            return

        actual = self.cabeza
        while actual.siguiente:
            actual = actual.siguiente

        actual.siguiente = nuevo_nodo

    def Eliminar_Nodo_Al_Inicio(self):
        if self.cabeza is None:
            print("La lista está vacía.")
            return
        # La cabeza apunta a su nodo siguiente (desvincula el primer nodo)
        self.cabeza = self.cabeza.siguiente

    def Eliminar_Nodo_Al_Final(self):
        if self.cabeza is None:
            print("La lista está vacía.")
            return

        if self.cabeza.siguiente is None:
            self.cabeza = None
            return

        # Recorre hasta el penúltimo nodo
        actual = self.cabeza
        while actual.siguiente.siguiente:
            actual = actual.siguiente

        # El penúltimo nodo ahora apunta a None (desvincula el último nodo)
        actual.siguiente = None

    def Imprimir_ListaEnlazada(self):
        actual = self.cabeza
        while actual:
            print(actual.numero, "->", end=" ")
            actual = actual.siguiente
        print("None")


# ==========================================
# 2. PRUEBAS DE EJECUCIÓN (DESPUÉS DE LAS CLASES)
# ==========================================

# Caso A: Prueba de eliminación al inicio sobre la lista original (3 -> 4 -> 5 -> None)
mi_lista_1 = ListasEnlazadas()
mi_lista_1.Insertar_Nodo_Al_Inicio(5)
mi_lista_1.Insertar_Nodo_Al_Inicio(4)
mi_lista_1.Insertar_Nodo_Al_Inicio(3)

print("Lista inicial:")
mi_lista_1.Imprimir_ListaEnlazada()

print("\nEliminando al inicio:")
mi_lista_1.Eliminar_Nodo_Al_Inicio()
mi_lista_1.Imprimir_ListaEnlazada()


# Caso B: Prueba de eliminación al final sobre una lista original limpia (3 -> 4 -> 5 -> None)
mi_lista_2 = ListasEnlazadas()
mi_lista_2.Insertar_Nodo_Al_Inicio(5)
mi_lista_2.Insertar_Nodo_Al_Inicio(4)
mi_lista_2.Insertar_Nodo_Al_Inicio(3)

print("\nEliminando al final (sobre la lista original):")
mi_lista_2.Eliminar_Nodo_Al_Final()
mi_lista_2.Imprimir_ListaEnlazada()