# Proyecto: simulador de cajero automático en terminal
# Materia: Laboratorio de Programación 1
# Colegio Universitario del Valle de Beraca

Este proyecto es un simulador de cajero automático CLI desarrollado en Python. Se enfoca en la **modularidad**, el **manejo de estados** (persistencia de saldo en el ciclo principal) y el **control de errores** en la entrada de datos.

## Caracterísiticas
**Autenticación:** emula la autenticación mediante NIP (el sistema verifica que la entrada sea, exclusivamente, un número de cuatro dígitos).
**Generación dinámica:** el saldo inicial es generado por una función random que se maneja en parámetros determinados.
**Gestión de transacciones:** la variable "saldo" se actualiza con cada transacción.
**Robustez:** se incluye gestión de errores para evitar cierres inesperados por entradas no numéricas o montos inválidos.
**Modularidad:** el código se organiza en un paquete llamado "helpers" y se maneja mediante la función main.

## Estructura del proyecto:
```text
.
├── main.py              # Punto de entrada y ciclo principal
├── helpers/             # Paquete con lógica modular
│   ├── autenticacion.py # Validación de acceso
│   ├── generarSaldo.py  # Lógica de inicio de cuenta
│   ├── menu.py          # Interfaz de usuario en consola
│   ├── retiro.py        # Lógica de retiro y validación de fondos
│   └── deposito.py      # Lógica de incremento de saldo
└── .gitignore           # Exclusión de archivos compilados (__pycache__)
