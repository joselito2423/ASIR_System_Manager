# *******************************************************
# ASIR SYSTEM MANAGER v0.1
# Archivo: menu3.py
# Descripción: Monitorización del equipo
# *******************************************************

# Importamos la biblioteca subprocess
import subprocess

# *******************************************************
# FUNCIÓN 1: Información de las interfaces de red
# *******************************************************

def interfaces_red():
    try:
        # Ejecutamos el comando ip a del sistema operativo.
        resultado = subprocess.run(
            ["ip", "a"],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        # Comprobamos si el comando se ha ejecutado
        # correctamente mediante su código de retorno
        if resultado.returncode == 0:
            print("\n**********************************")
            print("       INTERFACES DE RED")
            print("**********************************") 
            
            # Mostramos la salida del comando
            print(resultado.stdout)
        else:
            # Mostramos el error devuelto por el sistema
            print("\nError al consultar las interfaces de red")
            print(resultado.stderr)
            
    except FileNotFoundError:
        print("\nError: no se encuentra el comando ip.")
    
    except PermissionError:
        print("\nError: no dispone de los permisos necesarios.")
        
    except subprocess.timeoutExpired:
        print("\nError: se ha superado el tiempo de espera.")
        
    except OSError as error:
        print(f"\nError al ejecutar el comando: {error}")
        
# *******************************************************
# FUNCIÓN 2: Información de la memoria RAM
# *******************************************************

def memoria_ram():
    try:
        # Ejecutamos el comando free -h para consultar
        # la memoria RAM y la memoria de intercambio.
        resultado = subprocess.run(
            ["free", "-h"],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        # Comprobamos si el comando se ha ejecutado
        # correctamente
        if resultado.returncode == 0:
            print("\n***********************************")
            print("    INFORMACIÓN DE MEMORIA RAM       ")
            print("*************************************")
            
            # Mostramos la salida estándar del comando
            print(resultado.stdout)
            
        else:
            # Mostramos la salida de errores devueltos por el sistema
            print("\nError al consultar la memoria RAM")
            print(resultado.stderr)
            
    except FileNotFoundError:
        print("\nError: no se encuentra el comando free.")
        
    except PermissionError:
        print("\nError: no dispone de los permisos necesarios.")
        
    except subprocess.TimeoutExpired:
        print("\nError: se ha superado el tiempo de espera.")
        
    except OSError as error:
        print(f"\nError al ejecuar el comando: {error}")
        
# *******************************************************
# FUNCIÓN 3: Información de los sistemas de archivos
# *******************************************************

def sistemas_archivos():
    try:
        # Ejecutamos el comando df -h para consultar
        # el espacio de los sistemas de archivos.
        resultado = subprocess.run(
            ["df","-h"],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        # Comprobamos el código de retorno del comando.
        if resultado.returncode == 0:
            print("\n***********************************")
            print(" INFORMACIÓN DE SISTEMAS DE ARCHIVOS ")
            print("*************************************")
            
            # Mostrar la salida estándar del comando.
            print(resultado.stdout)
        
        else:
            # Mostramos los errores devueltos por el sistema.
            print("\nError al consultar los sistemas de archivos.")
            print(resultado.stderr)
            
    except FileNotFoundError:
        print("\nError: no se encuentra el comando df.")

    except PermissionError:
        print("\nError: no dispone de los permisos necesarios.")

    except subprocess.TimeoutExpired:
        print("\nError: se ha superado el tiempo de espera.")

    except OSError as error:
        print(f"\nError al ejecutar el comando: {error}")
        
# *******************************************************
# FUNCIÓN 4: Comprobación de conectividad
# *******************************************************

def comprobar_conectividad():
    # Definimos la ip de destino
    destino = "192.168.50.10"
    
    try:
        # Ejecutamos el comando ping utilizando
        # dos solicitudes ICMP al equipo destino
        resultado = subprocess.run(
            ["ping", "-c", "2", "-W", "3", destino],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        print("\n**********************************")
        print("   COMPROBACIÓN DE CONECTIVIDAD     ")
        print("************************************")
        print(f"Dirección IP de destino: {destino} ")
        
        # Mostramos la salida del comando aunque no haya
        # obtenido respuesta.
        print(resultado.stdout)
        
        # Comprobamos el código de retorno
        if resultado.returncode == 0:
            print("\nConectividad comprobado correctamente")
        
        elif resultado.returncode == 1:
            print("\nNo se ha obtenido respuesta del destino")
        
        else:
            print("\nError durante la ejecución del ping")
            
        # Mostramos el código de retorno si existe
        if resultado.stderr:
            print(resultado.stderr)

        # Mostramos el código de retorno del proceso.
        print(f"\nCódigo de retorno: {resultado.returncode}") 
        
    except FileNotFoundError:
        print("\nError: no se encuentra el comando ping.")
              
    except PermissionError:
        print("\nError: no dispone de los permisos necesarios.") 
        
    except subprocess.TimeoutExpired:
        print("\nError: se ha superado el tiempo de espera.")     
        
    except OSError as error:
        print(f"\nError al ejecutar el comando: {error}")
        
        
# *******************************************************
# SUBMENÚ 3: Monitorización del equipo
# *******************************************************       

def mostrar_menu():
    
    # Mantenemos activo el submenú hasta que el usuario
    # seleccione la opción de volver al menú principal
    
    while True:
        print("\n**********************************")
        print("    MONITORIZACIÓN DEL EQUIPO       ")
        print("************************************")
        print("1.- Información de las interfaces de red")
        print("2.- Información de la memoria RAM ")
        print("3.- Información de los sistemas de archivos")
        print("4.- Comprobación de conectividad")
        print("0.- Volver al menú principal")

        # Solicitamos la opción al usuario
        opcion = input("\nSeleccione una opción: ")
        
         # Ejecutamos la función correspondiente.
        if opcion == "1":
            interfaces_red()

        elif opcion == "2":
            memoria_ram()

        elif opcion == "3":
            sistemas_archivos()

        elif opcion == "4":
            comprobar_conectividad()

        elif opcion == "0":
            # Finalizamos la función y regresamos
            # al menú principal.
            return

        else:
            print("\nError: opción no válida.")
            
        # Esperamos antes de volver a mostar la función
        input("\nPulse Enter para continuar...")