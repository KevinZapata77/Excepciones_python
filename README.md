# GA1-220501096-01-AA1-EV05 – Python Intermedio: Manejo de Excepciones

## Descripción del proyecto

Este proyecto fue desarrollado como evidencia de aprendizaje del SENA para practicar el manejo de excepciones en Python.

La actividad incluye ejemplos básicos y un reto práctico donde se aplican estructuras como `try`, `except`, `else`, `finally`, excepciones específicas, validación de datos, uso de `raise` y creación de excepciones personalizadas.

## Estructura del proyecto

```text
excepciones/
│── ejemplos/
│   │── 01_try_except.py
│   │── 02_else_finally.py
│   │── 03_excepciones_especificas.py
│   │── 04_raise.py
│   │── 05_validacion_datos.py
│   │── 06_excepcion_personalizada.py
│
│── reto/
│   │── dividir_numeros.py
│
│── README.md
│── .gitignore
```

## ¿Qué son las excepciones?

Las excepciones son errores que ocurren durante la ejecución de un programa. En Python, estos errores pueden ser controlados para evitar que el programa se detenga inesperadamente.

El manejo de excepciones permite mostrar mensajes claros al usuario y continuar con una ejecución más segura del programa.

## Diferencia entre except, else y finally

### except

El bloque `except` se ejecuta cuando ocurre un error dentro del bloque `try`.

Ejemplo:

```python
except ValueError:
    print("Debe ingresar un número válido.")
```

### else

El bloque `else` se ejecuta solamente si no ocurre ningún error dentro del bloque `try`.

Ejemplo:

```python
else:
    print("La operación fue exitosa.")
```

### finally

El bloque `finally` se ejecuta siempre, ocurra o no ocurra un error.

Ejemplo:

```python
finally:
    print("Operación finalizada")
```

## Reto práctico

El reto consiste en crear una función llamada `dividir_numeros()`.

La función realiza lo siguiente:

1. Solicita dos números al usuario.
2. Convierte los datos ingresados a números enteros.
3. Realiza la división del primer número entre el segundo.
4. Maneja errores con `ValueError` y `ZeroDivisionError`.
5. Muestra el mensaje final: `Operación finalizada`.

## Código principal del reto

```python
def dividir_numeros():
    try:
        numero1 = int(input("Ingrese el primer número: "))
        numero2 = int(input("Ingrese el segundo número: "))

        resultado = numero1 / numero2

    except ValueError:
        print("Error: debe ingresar solamente números enteros.")

    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")

    else:
        print(f"El resultado de la división es: {resultado}")

    finally:
        print("Operación finalizada")
```

## Capturas de ejecución del reto

En esta sección se deben agregar las capturas tomadas desde la terminal.

### Ejecución correcta

```text
Ingrese el primer número: 10
Ingrese el segundo número: 2
El resultado de la división es: 5.0
Operación finalizada
```

### Error por dato inválido

```text
Ingrese el primer número: hola
Error: debe ingresar solamente números enteros.
Operación finalizada
```

### Error por división entre cero

```text
Ingrese el primer número: 10
Ingrese el segundo número: 0
Error: no se puede dividir entre cero.
Operación finalizada
```

## Cómo ejecutar el proyecto

Abrir la terminal en la carpeta principal del proyecto y ejecutar:

```bash
python reto/dividir_numeros.py
```

Para ejecutar los ejemplos:

```bash
python ejemplos/01_try_except.py
python ejemplos/02_else_finally.py
python ejemplos/03_excepciones_especificas.py
python ejemplos/04_raise.py
python ejemplos/05_validacion_datos.py
python ejemplos/06_excepcion_personalizada.py
```

## Reflexión personal

El manejo de excepciones es importante porque permite que los programas sean más seguros, organizados y fáciles de usar. Cuando se controlan los errores, el usuario recibe mensajes claros y el programa no se detiene de manera inesperada.

En proyectos reales, el manejo de errores ayuda a prevenir fallos, proteger la información y mejorar la calidad del software.

## Autor

Kevin Zapata  
SENA  
Ficha: 3114227
