# Ejemplo básico de manejo de errores con try y except

try:
    numero = int(input("Ingrese un número entero: "))
    print(f"El número ingresado fue: {numero}")

except ValueError:
    print("Error: debe ingresar un número entero válido.")
