def programa_colas():
    cola = []
    
    while True:
        print("\n=== MENÚ DE COLAS (FIFO) ===")
        print("1. Insertar cola")
        print("2. Borrar en cola")
        print("3. Listar cola")
        print("4. Salir")
        
        opcion = input("Seleccione una opción (1-4): ").strip()
        
        if opcion == "1":
            try:
                numero = float(input("Ingrese el número que desea insertar en la cola: "))
                cola.append(numero)
                print(f"-> Éxito: Se ingresó el número {numero} a la cola.")
            except ValueError:
                print("-> Error: Debe ingresar un valor numérico válido.")
                
        elif opcion == "2":
            if len(cola) > 0:
                # El primer elemento que entró es el primero que sale
                eliminado = cola.pop(0)
                print(f"-> Éxito: Se retiró el elemento {eliminado} de la cola.")
            else:
                print("-> La cola está vacía. No hay elementos para borrar.")
                
        elif opcion == "3":
            if len(cola) > 0:
                print("\nContenido actual de la cola (desde el primero al último ingresado):")
                for i, elemento in enumerate(cola, start=1):
                    print(f"  Posición {i}: {elemento}")
            else:
                print("-> La cola está actualmente vacía.")
                
        elif opcion == "4":
            print("Saliendo del menú de Colas...")
            break
        else:
            print("-> Opción no válida. Por favor, elija entre 1 y 4.")

def main():
    repetir = True
    while repetir:
        programa_colas()
        
        # Preguntar si se desea ejecutar nuevamente el programa
        respuesta = input("\n¿Desea ejecutar nuevamente el programa de Colas? (s/n): ").strip().lower()
        if respuesta != 's':
            repetir = False
            print("Programa de Colas finalizado.")

if __name__ == "__main__":
    main()