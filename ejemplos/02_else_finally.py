# Ejemplo usando try, except, else y finally

try:
    numero = int(input("Ingrese un número entero: "))

except ValueError:
    print("Error: el dato ingresado no es un número entero.")

else:
    print(f"El número se ingresó correctamente: {numero}")

finally:
    print("Proceso terminado.")
