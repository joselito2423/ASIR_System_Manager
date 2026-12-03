
# *******************************************************
# ASIR SYSTEM MANAGER v0.1
# Archivo: main.py
# Descripción: Menú principal de la aplicación
# *******************************************************

# Importamos los módulos de nuestra práctica

import menu1
import menu2
import menu3

# Función encargada de mostrar el menú principal 
# y devolver la opción seleccionada por el usuario

def menu_principal():
    print("**********************************")
    print("    ASIR SYSTEM MANAGER v0.1      ")
    print("**********************************")
    print("1.- Información del sistema")
    print("2.- Gestión de archivos y copias")
    print("3.- Monitorización del equipo")
    print("0.- Salir")
    
    # Solicitamos una opción al usuario
    opcion = input("\nSeleccione una opción: ")
    
    # Devolvemos la opción seleccionada
    return opcion

# Función encargada de controlar el flujo 
# de ejecución de nuestra aplicación.

def main():
    
    # Mantenemos activo el menú principal
    while True: 
        
        # Recogemos la opción seleccionada
        opcion = menu_principal()
        
        # Accedemos al módulo de información del sistema.
        
        if opcion == "1":
            menu1.mostrar_menu()
            
        # Accedemos al módulo de gestion de archivos.
        
        elif opcion == "2":
            menu2.mostrar_menu()
        
        # Accedemos al módulo de monitorizacion
        
        elif opcion == "3":
            menu3.mostrar_menu()
            
        # fin de la ejecución del programa
        
        elif opcion == "0":
            print("\nSaliendo del ASIR System Manager...")
            break
        
        # Controlamos las opciones incorrectas
        
        else:
            print("\nError: opción no válida. Intentelo de nuevo")
        
if __name__ == "__main__":
    main()