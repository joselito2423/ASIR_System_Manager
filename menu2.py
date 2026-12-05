# ***********************************************
# ASIR SYSTEM MANAGER v0.1
# Archivo: menu2.py
# Descripción: Gestión de archivos y copias
# ************************************************

# Importación de módulos os y shutil
import os
import shutil


# *******************************************************
# FUNCIÓN 1: Copiar un archivo mediante shutil.copy()
# *******************************************************

def copiar_archivo():
    # Obtenemos la ruta base del proyecto
    base = os.path.dirname(os.path.abspath(__file__))
    
    # Construimos las rutas necesarias
    laboratorio = os.path.join(base, "laboratorio")
    salidas = os.path.join(laboratorio, "salidas")
    
    # Definimos el archivo de origen y de destino
    origen = os.path.join(laboratorio, "ejemplo.txt")
    destino = os.path.join(salidas, "copia_ejemplo.txt")
    
    try: 
        # Comprobamos que el archivo original existe (ejemplo.txt)
        if not os.path.isfile(origen):
            print("\nError: el archivo origen no existe.")
            return
        
        # Creamos el directorio salidas si no existe
        if not os.path.exists(salidas):
            os.mkdir(salidas)
            
        # Evitamos sobreescribir un archivo existente
        if os.path.exists(destino):
            print("\nError: el archivo o directorio ya existe")
            return
        
        # Realizamos la copia del archivo
        shutil.copy(origen, destino)
        
        # Informamos al usuario del resultado
        print("\nArchivo copiado correctamente")
        print(f"Origen: {origen}")
        print(f"Destino: {destino}")
        
    except FileNotFoundError:
        print("\nError: no se encuentra el archivo o el directorio")
        
    except PermissionError:
        print("\nError: no dispone de los permisos suficientes")
        
    except OSError as error:
        print(f"Error al crear el archivo: {error}")
        
# *******************************************************
# FUNCIÓN 2: Copiar un archivo conservando metadatos
# *******************************************************

def copiar_metadatos():
    # Obtenemos la ruta base de nuestro proyecto
    base = os.path.dirname(os.path.abspath(__file__))
    
    # Cosntruimos las rutas necesarias
    laboratorio = os.path.join(base, "laboratorio")
    salidas = os.path.join(laboratorio, "salidas")
    
    # Definimos el archivo de origen y destino
    origen = os.path.join(laboratorio, "ejemplo.txt")
    destino = os.path.join(salidas, "copia_metadatos.txt")
    
    try:
        # Comprobamos que el archivo original existe
        if not os.path.isfile(origen):
            print("\nError: el archivo origen ya existe")
            return
        
        # Creamos el directorio salidas si no existe
        if not os.path.exists(salidas):
            os.mkdir(salidas)
            
        # Evitamos que se sobreescriba archivos existentes.
        if os.path.exists(destino):
            print("\nError: El archivo destino ya existe")
            return
        
        # Copiasmos el archivo conservando los metadatos
        
        shutil.copy2(origen, destino)
        
        # Mostramos el resultado de la operación
        print("\nEl archivo se ha creado correctamente")
        print(f"Origen: {origen}")
        print(f"Destino: {destino}")
        
    except FileNotFoundError:
        print("\nError: no se encuentra el archivo o el directorio")
        
    except PermissionError:
        print("\nError: no tiene los permisos necesarios")
        
    except OSError as error:
        print(f"\nError al copiar el archivo: {error}")

# *******************************************************
# FUNCIÓN 3: Consultar el espacio en disco
# *******************************************************

def espacio_disco():
    # Obtenemos la ruta base del proyeto
    base = os.path.dirname(os.path.abspath(__file__))
    
    try:
        # Obtenemos el espacio total, utilizado y libre.
        total, usado, libre = shutil.disk_usage(base)
        
        # Convertimos los valores de bytes a GB
        
        total_gib = total / (1024 ** 3)
        usado_gib = usado / (1024 ** 3)
        libre_gib = libre / (1024 ** 3)
        
        # Mostramos el resultado con dos decimales
        print("\n*****************************")
        print("        Espacio Disco          ")
        print("*******************************")
        print(f"Espacio total: {total_gib:.2f} GiB")
        print(f"Espacio utilizado: {usado_gib:.2f} GiB")
        print(f"Espacio libre: {libre_gib:.2f} GiB")
        
    except PermissionError:
        print("\nError: no dipone de los permisos necesarios")
        
    except OSError as error:
        print(f"\nError al consultar el disco: {error}")
        

# *******************************************************
# FUNCIÓN 4: Crear un archivo comprimido ZIP
# *******************************************************

def crear_zip():
    # Obtenemos la ruta base del proyecto
    base = os.path.dirname(os.path.abspath(__file__))
    
    # Construimos las rutas de los directorios
    laboratorio = os.path.join(base, "laboratorio")
    salidas = os.path.join(laboratorio, "salidas")
    carpeta_prueba = os.path.join(salidas, "pruebas_shutil")
    
    # Definimos las rutas de los archivos
    origen = os.path.join(laboratorio, "ejemplo.txt")
    archivo_prueba = os.path.join(carpeta_prueba, "ejemplo.txt")
    
    # Definimos el nombre del archivo comprimido
    destino = os.path.join(salidas, "copias_seguridad")
    
    try:
        # Comprobamos que el archivo original no existe
        if not os.path.isfile(origen):
            print("\nError: el archivo de origen ya existe")
            return
        
        # Creamos el directorio salidas si no existe
        if not os.path.exists(salidas):
            os.mkdir(salidas)

        # Evitamos sobreescribir un archivo Zip existente
        if os.path.exists(destino + ".zip"):
            print("\nError: el archivo ZIP ya existe")
            return
        
        # Creamos nuestro propio directorio de prueba
        if not os.path.exists(carpeta_prueba):
            os.mkdir(carpeta_prueba)
            
        # Copiamos el archivo si todavia no existe.
        if not os.path.exists(archivo_prueba):
            shutil.copy2(origen, archivo_prueba)
            
        # Comprimimos el contenido del directorio
        archivo_zip = shutil.make_archive(
            destino, "zip", carpeta_prueba
        )
        
        # Mostramos el resultado de la operación
        print("\nEl archivo ZIP ha sido creado correctamente")
        print(f"Origen: {carpeta_prueba}")
        print(f"Destino: {archivo_zip}")
    
    except FileNotFoundError:
        print("\nError: no se encuentra el archivo o el directorio.")
        
    except PermissionError:
        print("\nError: no dispone de los permisos necesarios")

    except OSError as error:
        print(f"Error al crear el archivio ZIP: {error}")
        

# *******************************************************
# SUBMENÚ 2: Gestión de archivos y copias
# *******************************************************

def mostrar_menu():
    
    while True:
        print("\n****************************************")
        print("       GESTIÓN DE ARCHIVOS Y COPIAS       ")
        print("******************************************")
        print("1.- Copiar un archivo")
        print("2.- Copiar conservando metadatos")
        print("3.- Consultar espacio del disco")
        print("4.- Crear un archivo comprimido Zip")
        print("0.- Volver al menú principal")
    
        # Solicitamos al usuario un opcion
        opcion=input("\nSeleccione un opción: ")
    
        # Ejecutamos la función correspondiente
        if opcion == "1":
            copiar_archivo()
        
        elif opcion == "2":
            copiar_metadatos()
        
        elif opcion == "3":
            espacio_disco()
        
        elif opcion == "4":
            crear_zip()
    
        elif opcion == "0":
            # Finaliza la función y volvemos 
            # al menú principal
            return
        
        else:
            print("\nError: opción inválida")
        
    
        # Esperamos que el usuario pulse Enter  
        # Para regresar al submenú
    
        input("\nPulse Enter para continuar...")