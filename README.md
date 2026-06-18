# Sistema de Gestión de Restaurante

Este proyecto consiste en un sistema básico de gestión de restaurante desarrollado en Python, aplicando los principios fundamentales de la Programación Orientada a Objetos (POO) y una organización modular del software.

## Estructura del Proyecto

El software se encuentra organizado en módulos independientes para separar correctamente las responsabilidades del sistema:

- **modelos/**: Contiene las definiciones de las entidades de datos básicas (`Producto` y `Cliente`).
- **servicios/**: Alberga la lógica de negocio y administración del sistema (`Restaurante`).
- **main.py**: Archivo principal que actúa como punto de arranque del programa, coordinando la ejecución y la comunicación entre los distintos módulos mediante importaciones.

## Reflexión sobre la Modularización

La modularización de software y la separación de responsabilidades facilitan el mantenimiento y la escalabilidad del código. Al aislar las entidades de la lógica de negocio, se logra un sistema mucho más limpio, legible y propenso a menos errores durante futuras expansiones.