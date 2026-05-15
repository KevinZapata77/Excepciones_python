# Ejemplo de manejo de excepciones específicas

try:
    numero1 = int(input("Ingrese el primer número: "))
    numero2 = int(input("Ingrese el segundo número: "))

    resultado = numero1 / numero2
    print(f"Resultado: {resultado}")

except ValueError:
    print("Error: debe ingresar solamente números.")

except ZeroDivisionError:
    print("Error: no se puede dividir entre cero.")
