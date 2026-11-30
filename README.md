# Carrera de tortugas con Python Turtle

Taller individual de Programación 1 · Universidad Central del Ecuador

- **Estudiante:** Francisco Xavier Pástor Ortega
- **Paralelo:** 01
- **Fecha:** 30/11/2026

## Cómo ejecutarlo

Con Python 3 instalado, ejecutar `python carrera_tortugas.py`. Se abre una ventana gráfica con la carrera de cuatro tortugas.

## Captura de pantalla

![Carrera de tortugas funcionando](captura.png)

## Funciones añadidas

- `pedir_pronostico()`: pide el color con `textinput()` y repite con un `while` hasta que sea uno de los cuatro válidos. Devuelve el color.
- `cuenta_regresiva()`: con un `for` muestra 3, 2, 1 y "¡COMIENZA LA CARRERA!" en la ventana y en la terminal, con pausas de `time.sleep(1)`.
- `iniciar_carrera()` (modificada): agregué el impulso. Si `random.randint(1, 100) <= 20` (20 %), la tortuga suma 20 pasos. Ahora devuelve el ganador con `return`.
- `mostrar_mensaje()`: dibuja un cuadro blanco y escribe adentro el ganador, con el color de la tortuga ganadora.
- `reiniciar_posiciones()`: devuelve las 4 tortugas a la salida con `goto()` y `setheading(0)`, borra el cuadro del ganador y deja la tortuga escritora como al inicio.
- `quiere_jugar_otra_vez()`: pregunta `s` o `n` y valida la respuesta.
- `dibujar_cuadro()` y `dibujar_escenario()`: dibujan los carriles, la línea de salida, la meta de ajedrez y el título.
- Bucle principal `while jugar_otra_vez`: repite pronóstico, cuenta regresiva, carrera y resultado sin cerrar la ventana.

## Pruebas realizadas

- Verifiqué el impulso con un `print` temporal, que luego borré.
- Escribí un color inválido (`rojo`) y volvió a preguntar.
- Escribí un color válido y comenzó la cuenta regresiva.
- El ganador apareció en la ventana, con "Acertaste" o "Perdiste".
- Respondí `p` en "¿Jugar otra vez?" y volvió a preguntar.