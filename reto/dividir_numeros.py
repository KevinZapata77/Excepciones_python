# Reto práctico: Manejo de excepciones
# Función dividir_numeros()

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


if __name__ == "__main__":
    dividir_numeros()
