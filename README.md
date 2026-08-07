# Juego Adivina el Número

## Descripción

Este proyecto consiste en un juego desarrollado en Python en el que el jugador debe adivinar un número secreto generado aleatoriamente.

El programa permite:

* Seleccionar un nivel de dificultad.
* Generar un número secreto según el nivel seleccionado.
* Realizar hasta 5 intentos para adivinar el número.
* Recibir pistas indicando si el número secreto es mayor o menor.
* Validar los datos ingresados por el usuario.
* Jugar nuevamente al finalizar una partida.

## Niveles de dificultad

El juego cuenta con tres niveles:

* **Fácil:** número entre 1 y 10.
* **Medio:** número entre 1 y 20.
* **Difícil:** número entre 1 y 50.

## Tecnologías utilizadas

* Python 3

## Conceptos utilizados

En este proyecto se aplican los siguientes conceptos:

* `random` para generar el número secreto.
* Variables para almacenar datos del juego.
* Condicionales (`if`, `elif`, `else`) para tomar decisiones.
* Ciclos `while` para controlar el juego y los intentos.
* `break` para finalizar ciclos cuando sea necesario.
* `try` y `except` para validar entradas y evitar errores.
* `input()` para recibir datos del usuario.
* Comparadores para verificar el número ingresado y el rango permitido.

## Ejecución del programa

1. Descargar o clonar el repositorio.
2. Abrir una terminal en la carpeta del proyecto.
3. Ejecutar el archivo principal:

```bash
python main.py
```

4. Seleccionar un nivel de dificultad.
5. Intentar adivinar el número secreto en un máximo de 5 intentos.
6. Al finalizar, elegir si se desea jugar nuevamente.