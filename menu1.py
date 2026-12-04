# ***********************************************
# ASIR SYSTEM MANAGER v0.1
# Archivo: menu1.py
# Descripción: Información del sistema
# ************************************************


import os

# ***************************************************
# FUNCIÓN 1: Obtener el nombre del equipo
# ***************************************************

def nombre_equipo():
    # Obtenemos el nombre del equipo mediante os.name().
    nombre = os.uname().nodename

    # Mostramos el nombre del equipo por pantalla.
    print(f"\nNombre del equipo: {nombre}")
    
# ***************************************************
# FUNCIÓN 2: Obtener el nombre del sistema operativo
# ***************************************************   
 
def tipo_sistema():
    # Obtenemos el tipo de sistema operativo del equipo a través de os.name
    sistema = os.name
    
    # Mostramos el resultado por pantalla
    print(f"\nTipo de sistema operativo: {sistema}")
    

# ***************************************************
# FUNCIÓN 3: Obtener el número de CPU lógicas
# *************************************************** 

def numero_cpu():
     # Obtenemos el número de CPU lógicas
    cpu = os.cpu_count()
     
     # Conmprobamos si se ha obtenido la información
    if cpu is None:
            print(f"\nNo se ha podido obtener la información del número de CPU.")
    else:
        print(f"\nEl numero de CPU lógicas: {cpu}")
        
# ***************************************************
# FUNCIÓN 4: Obtener el directorio de trabajo actual
# *************************************************** 

def directorio_actual():
    # Obtenemos la ruta absoluta del directorio de trabajo
    directorio = os.getcwd()
    
    # Mostrmos la ruta por pantalla
    print(f"\nDirectorio actual: {directorio}")
    
# ***************************************************
# FUNCIÓN 5: Listar laboratorio
# *************************************************** 
    
def listar_laboratorio():
    # Construimos la ruta del direcorio Laboratorio
    # a partir de la ubicación del menu.py
    
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "laboratorio")
    
    try:
        
        # Obtenemos una lista con el contenido del directorio
        contenido = os.listdir(ruta)
        
        print(f"\nContenido del directorio laboratorio:")
        
        # Recorremos la lista y mostramos cada elemento.
        
        for elemento in contenido:
            print(f"- {elemento}")
    
    except FileNotFoundError:
        print("\nError: el directorio laboratorio no existe")
        
    except PermissionError:
        print("\nError: No dispones de permisos suficientes")
        
    except OSEerror as error:
        print(f"\nError al listar el directorio: {error}")
        

# ***************************************************
# FUNCIÓN 6: Crear un directorio de prueba
# *************************************************** 

def crear_directorio():
    # Obtenemos la ruta base del proyecto
    base = os.path.dirname(os.path.abspath(__file__))
    
    # Construimos las rutas de los directorios
    laboratorio = os.path.join(base, "laboratorio")
    salidas = os.path.join(laboratorio, "salidas")
    destino = os.path.join(salidas, "prueba_os")
    
    try:
        # Creamos el directorio salidas si no existe
        if not os.path.exists(salidas):
            os.mkdir(salidas)
        
        # Comprobamos si el directorio prueba ya existe
        if os.path.exists(destino):
            print("\nError: el directorio de prueba ya existe")
        else:
            # Creamos el directorio de prueba
            os.mkdir(destino)
            print("\nDirecorio creado correctamente.")
            print(f"Ruta: {destino}")
    
    except FileNotFoundError:
        print("\nError el directorio no existe")
        
    except PermissionError:
        print("\nNo tiene los permisos suficientes")
        
    except OSError as error:
        print(f"\nError al crear el directorio: {error}")

# *******************************************************
# SUBMENÚ 1: Información del sistema
# *******************************************************

def mostrar_menu():
    # Mantenemos activo el submenú hasta seleccionar salir.
    while True:
        print("\n****************************************")
        print("        INFORMACIÓN DEL SISTEMA            ")
        print("******************************************")
        print("1.- Nombre del Equipo")
        print("2.- Tipo de Sistema Operativo")
        print("3.- Número de CPU lógicas")
        print("4.- Direcorio de Trabajo Actual")
        print("5.- Listar Contenido del Laboratorio") 
        print("6.- Crear Directorio de Prueba")
        print("0.- Salir")

        # Solicitamos una opción al usuario
        opcion = input("\nSeleccione una opción: ")
        
        # Ejecutamos la función correspondiente
        
        if opcion == "1":
            nombre_equipo()
        
        elif opcion == "2":
            tipo_sistema()
            
        elif opcion == "3":
            numero_cpu()
        
        elif opcion == "4":
            directorio_actual()
            
        elif opcion == "5":
            listar_laboratorio()
        
        elif opcion == "6":
            crear_directorio()
            
        elif opcion == "0":
            # Finalizamos la función y regresamos al menú principal
            return

        else:
            print("\nError: opción no válida")
            
        # Esperamos antes de mostrar el menú
        input("\nPulse Enter para volver al menu principal...")