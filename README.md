# ASIR_System_Manager

1. Descripción del proyecto

Proyecto desarrollado para la asignatura de Python de segundo curso de Administración 
de Sistemas Informáticos en Red.

ASIR System Manager es una aplicación de consola desarrollada en Python que permite realizar
las siguientes tares de administración, gestión y monitorización de un sistema operativo.

2. Objetivos

* Aplicar los conocimientos adquiridos mediante programación modular.
* Desarrollar una aplicación mediante progrmación modular y funciones.
* Utilizar las bibliotecas estándar os, shutil y subprocess.
* Implementar mecanismos de control de errores y excepiones.
* Utilizr GitHub para el control de veriones del proyecto.

3. Requisitos

* Sistema operativo Ubuntu (en mi caso)
* Python 3.
* Git.
* Comandos del sistema: ip, free, df y ping.

4. Estructura del proyecto

ASIR_System_Manager/
├── main.py
├── menu1.py
├── menu2.py
├── menu3.py
├── README.md
├── .gitignore
└── laboratorio/
    ├── ejemplo.txt
    └── salidas/

el directorio salidas se genera automáticamente cuando es necesario y está 
excluido del control de versiones mediante el archivo .gitignore.

5. Funcionalidades

************************
Menú principal (main.py)
************************

* Acceso a los tres módulos de la aplicación.

* Control de opciones incorrectas.

* Navegación entre los diferentes submenús.

* Finalización de la aplicación.

**************************************
Módulo 1: Información del sistema (os)
**************************************

* Consultar el nombre del equipo.

* Consultar el tipo de sistema operativo.

* Consultar el número de CPU lógicas.

* Mostrar el directorio de trabajo actual.

* Listar el contenido del directorio laboratorio.

* Crear un directorio de prueba.

***********************************************
Módulo 2: Gestión de archivos y copias (shutil)
***********************************************

* Copiar archivos mediante shutil.copy().

* Copiar archivos conservando metadatos mediante shutil.copy2().

* Consultar el espacio total, utilizado y libre del disco.

* Crear archivos comprimidos en formato ZIP.

************************************************
Módulo 3: Monitorización del equipo (subprocess)
************************************************

* Consultar las interfaces de red mediante ip a.

* Consultar la memoria RAM mediante free -h.

* Consultar los sistemas de archivos mediante df -h.

* Comprobar la conectividad con la dirección IP 192.168.50.10 mediante ping.

6. Bibliotecas utilizadas

Biblioteca                    Finalidad

os                            Interacción con el sistema operativo y gestión de directorios.



shutil                        Gestión de archivos, copias y almacenamiento



subprocess                    Ejecución controlada de comandos del sistema operativo.


7. Instalación y ejecución

Clonar el repositorio:

git clone https://github.com/joselito2423/ASIR_System_Manager.git

Acceder al directorio del proyecto:

cd ASIR_System_Manager

Ejecutar la aplicación:

python3 main.py


8. Seguridad y control de errores

La aplicación incorpora mecanismos de control de excepciones, validación de opciones,
comprobación de rutas y protección frente a la sobrescritura de archivos existentes.

Las operaciones de escritura se realizan dentro del directorio laboratorio.

Los comandos del sistema operativo se ejecutan mediante listas de argumentos, sin utilizar shell=True.

9. Entorno de desarrollo

Ubuntu Server.

Oracle VirtualBox.

Visual Studio Code.

Remote SSH.

Python 3.

Git y GitHub.

10. Estado del proyecto

Versión: 0.1.

Proyecto académico de segundo curso de ASIR.