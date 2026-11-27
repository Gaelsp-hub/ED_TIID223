class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

def construir_arbol():
    valor_raiz = int(input("Valor para la raíz: "))
    raiz = Nodo(valor_raiz)
    
    # Usamos una lista normal como cola
    cola = [raiz]
    
    while cola:
        nodo_actual = cola[0]  # Miramos el primer elemento de la lista
        opcion = input(f"\nNodo actual [{nodo_actual.valor}] - ¿Agregar (i)zquierdo, (d)erecho, (s)iguiente nodo o (t)erminar?: ").lower()
        
        if opcion == 'i':
            if nodo_actual.izquierda is None:
                val = int(input("  -> Valor para el hijo izquierdo: "))
                nodo_actual.izquierda = Nodo(val)
                cola.append(nodo_actual.izquierda)
            else:
                print("  ! Este nodo ya tiene un hijo izquierdo.")
                
        elif opcion == 'd':
            if nodo_actual.derecha is None:
                val = int(input("  -> Valor para el hijo derecho: "))
                nodo_actual.derecha = Nodo(val)
                cola.append(nodo_actual.derecha)
            else:
                print("  ! Este nodo ya tiene un hijo derecho.")
                
        elif opcion == 's':
            cola.pop(0)  # Eliminamos el primer elemento para avanzar al siguiente nodo
            
        elif opcion == 't':
            break
            
        else:
            print("  ! Opción no válida. Usa i, d, s o t.")
            
    return raiz

def imprimir_arbol(nodo, nivel=0, prefijo="Raíz: "):
    if nodo is not None:
        print("   " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierda, nivel + 1, "Izquierda: ")
        imprimir_arbol(nodo.derecha, nivel + 1, "Derecha: ")

# Ejecución del programa
raiz = construir_arbol()
print("\n--- Estructura del Árbol ---")
imprimir_arbol(raiz)