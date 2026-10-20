def programa_pilas():
    pila = []
    
    while True:
        print("\n=== MENÚ DE PILAS (LIFO) ===")
        print("1. Insertar en pila")
        print("2. Borrar en pila")
        print("3. Listar pila")
        print("4. Salir")
        
        opcion = input("Seleccione una opción (1-4): ").strip()
        
        if opcion == "1":
            try:
                numero = float(input("Ingrese el número que desea apilar: "))
                pila.append(numero)
                print(f"-> Éxito: Se agregó el número {numero} a la pila.")
            except ValueError:
                print("-> Error: Debe ingresar un valor numérico válido.")
                
        elif opcion == "2":
            if len(pila) > 0:
                # El último elemento que entró es el primero que sale
                eliminado = pila.pop()
                print(f"-> Éxito: Se desapiló el elemento {eliminado}.")
            else:
                print("-> La pila está vacía. No hay elementos para borrar.")
                
        elif opcion == "3":
            if len(pila) > 0:
                print("\nContenido actual de la pila (desde la Cima hasta la Base):")
                # Se lista en orden inverso para representar visualmente la tope/cima arriba
                for i, elemento in enumerate(reversed(pila), start=1):
                    etiqueta = " (Cima)" if i == 1 else ""
                    print(f"  Nivel {i}: {elemento}{etiqueta}")
            else:
                print("-> La pila está actualmente vacía.")
                
        elif opcion == "4":
            print("Saliendo del menú de Pilas...")
            break
        else:
            print("-> Opción no válida. Por favor, elija entre 1 y 4.")

def main():
    repetir = True
    while repetir:
        programa_pilas()
        
        # Preguntar si se desea ejecutar nuevamente el programa
        respuesta = input("\n¿Desea ejecutar nuevamente el programa de Pilas? (s/n): ").strip().lower()
        if respuesta != 's':
            repetir = False
            print("Programa de Pilas finalizado.")

if __name__ == "__main__":
    main()