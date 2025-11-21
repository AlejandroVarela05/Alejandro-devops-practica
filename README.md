<div align="center">

# **Tienda Online – Práctica de Python y Programación Orientada a Objetos**

**Autor:** Alejandro Varela García

**Asignatura:** Arquitectura del Software 

</div>

---
##
## **Descripción general**

Este proyectó básicamente implementa una versión inicial de lo que sería una tienda online utilizando Python y el paradigma tan conocido de la Programación Orientada a Objetos (POO) vista en la asignatura. La aplicación desarrollada funciona completamente en consola, eso sí, me gustaría destacar que su diseño está elaborado de forma que pueda evolucionar más adelante hacia lo que sería una API REST mediante FastAPI.

La idea principal de este proyecto es modelar los elementos básicos los cuales intervendrán en nuestra tienda digital, como pueden ser los productos, usuarios y pedidos. Además, al mismo tiempo, se introduce lo que sería una capa de servicios los cuales actuarían como un intermediario entre las distintas clases además de coordinar todas las distintas operaciones de nuestro sistema. Desde mi perspectiva, creo que esta forma de estructurarlo permite que el código sea además de bastante claro que también sea fácil de implementar.

---
##
## **Estructura del proyecto**

La aplicación como bien pidio el profesor, se organizo de manera modular para de ese modo poder facilitar la lectura y el mantenimiento:

```
Tienda_online/
│
├── models/
│   ├── Producto.py
│   ├── Usuario.py
│   ├── Pedido.py
│   └── __init__.py
│
├── Services/
│   ├── Tienda_service.py
│   └── __init__.py
│
└── main.py
```

* `models/` contiene las clases principales que representan los elementos de nuestra tienda.
* `Services/` incluye la lógica operativa la cual gestiona usuarios, productos y pedidos.
* `main.py` sirve como punto de entrada y permite ejecutar una demostración completa del sistema.

---
##
## **Modelado del sistema**

---

### **Productos**

El sistema parte de una clase base llamada `Producto`, la cual define distintos atributos comunes como pueden ser:

* Identificador único, el cual fue generado automáticamente (usando `uuid`).
* Nombre del producto.
* Precio.
* Cantidad disponible en stock.

Además, incorpora métodos los cuales nos permiten comprobar si hay suficiente stock y actualizarlo cuando se realiza una compra.
A partir de esta clase base existen dos extensiones:

* `ProductoElectronico`: añade los meses de garantía.
* `ProductoRopa`: incorpora talla y color.

Cada una sobrescribe el método `__str__()` para mostrar una descripción la cual está adaptada a su categoría.

---

### **Usuarios**

El proyecto contiene una clase `Usuario` con los atributos esenciales:

* Identificador único.
* Nombre.
* Correo electrónico.

Esta clase incorpora el método `is_admin()`, el cual por defecto devuelve `False`.
A partir de la misma se definen dos tipos de usuarios:

* `Cliente`: añade la dirección postal.
* `Administrador`: sobrescribe `is_admin()` para devolver `True`, representando así su rol de gestión.

---

### **Pedidos**

La clase `Pedido` relaciona:

* Un cliente.
* Una lista de productos con sus cantidades.
* La fecha del pedido.
* Un identificador único.

Asimismo, calcula automáticamente el importe total de la compra además de mostrar un resumen detallado mediante su método `__str__()`.

---
##
## **Servicios de la tienda**

La clase `TiendaService` básicamente actúa como núcleo del sistema. Desde aquí se controlan todas las operaciones importantes y esenciales:

* Registrar usuarios (clientes o administradores).
* Añadir productos al inventario.
* Eliminar productos por identificador.
* Listar todo el inventario.
* Realizar pedidos verificando disponibilidad de stock.
* Guardar y consultar el historial de pedidos de un cliente.

Además, se encarga de descontar el stock correspondiente cada vez que se realiza una compra.

---
##
## **Ejecución del programa**

El archivo `main.py` muestra un ejemplo completo de lo que sería el funcionamiento:

1. Se crea una instancia de `TiendaService`.
2. Se registran varios clientes y un administrador.
3. Se generan productos de diferentes categorías y se añaden al inventario.
4. Se simulan varios pedidos con distintos productos.
5. Se consulta el historial de pedidos de un cliente.
6. Se imprimen en consola el resultado de cada operación y el stock actualizado.

---

<br>
<br>


<div align="center">
↓
</div>


<br> 
<br>

---
#
# **Ejecución con Docker**

Para completar definitivamente la práctica, lo que se ha hecho es incluir una imagen Docker la cual permite ejecutar la aplicación sin necesidad alguna de configurar Python manualmente en el sistema local. A continuación voy a comentar acerca de los distintos pasos que tendríais que seguir para la construcción y ejecución del contenedor.

---

## **Dockerfile**

El proyecto contiene un archivo `Dockerfile` con los siguientes pasos principales:

* Usa como base la imagen ligera `python:3.12-slim`.
* Establece el directorio de trabajo del contenedor.
* Copia el archivo `requirements.txt`.
* Instala las dependencias necesarias.
* Copia el código fuente completo al contenedor.
* Concede permisos adecuados.
* Define el comando final que ejecutará la aplicación (`main.py`).

---

## **Construcción de la imagen**

Desde la carpeta raíz del proyecto, se debe ejecutar el siguiente comando para de esa forma poder construir la imagen Docker:

```bash
docker build -t tiendaonline:1.0 .
```

Este comando generará una imagen llamada `tiendaonline` con la etiqueta `1.0`.

---

## **Ejecución del contenedor**

Una vez construida la imagen, la aplicación puede ejecutarse dentro de un contenedor utilizando:

```bash
docker run -it tiendaonline:1.0
```

Al hacerlo, se mostrará en consola el funcionamiento completo del sistema:

* Productos creados
* Usuarios registrados
* Pedidos simulados
* Stock actualizado

Todo ello ejecutado dentro del entorno aislado del contenedor.

---

## **Notas adicionales**

* El archivo `.dockerignore` evita copiar al contenedor archivos innecesarios como pueden ser cachés o entornos virtuales, haciendo la imagen más ligera y eficiente.
* El proyecto se ha preparado de una forma la cual facilita su futura extensión hacia una API con FastAPI, tal como se solicita el profesor.
---
