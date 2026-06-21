# Sistema de Gestión de Restaurante

## Nombre del estudiante

Byron Abarca

## Descripción del proyecto

Mi proyecto consiste en la creación de un sistema básico de gestión de restaurante desarrollado en Python utilizando Programación Orientada a Objetos (POO).

El sistema permite registrar productos disponibles y clientes, aplicando conceptos fundamentales de la programación orientada a objetos como clases, objetos, constructores, atributos, métodos, método especial str() e importaciones entre módulos, logrando una estructura organizada y funcional.

## Estructura del proyecto

```

├── restaurante_app/
|
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
|
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
|
└── README.md

## Funcionamiento

La clase Producto representa los alimentos y bebidas disponibles en el restaurante. Esta clase almacena información como el nombre del producto, la categoría y el precio.

La clase Cliente representa a las personas registradas en el sistema, almacenando información básica como el nombre y el número de teléfono.

La clase Restaurante administra los productos y clientes registrados mediante métodos que permiten agregar y mostrar la información almacenada.

El archivo main.py es el punto principal de ejecución del programa, donde se crean los objetos, se realizan las importaciones necesarias y se demuestra el funcionamiento del sistema.

## Reflexión

La modularización permite organizar mejor un programa al separar responsabilidades en diferentes archivos y clases. Esto facilita la lectura, el mantenimiento y la ampliación del código cuando el sistema necesita nuevas funcionalidades.

Además, la Programación Orientada a Objetos permite representar elementos del mundo real mediante objetos, utilizando clases con atributos y métodos que ayudan a crear sistemas más estructurados, reutilizables y fáciles de comprender.

## Estructura esperada
=== PRODUCTOS REGISTRADOS ===
Arroz marinero - Plato fuerte - $15.00
Naranjada - Bebida - $5.00

=== CLIENTES REGISTRADOS ===
Luis Castro (Luiscastro@correoo.com)
