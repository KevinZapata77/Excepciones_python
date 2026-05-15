# Ejemplo de lanzamiento de excepciones con raise

try:
    edad = int(input("Ingrese su edad: "))

    if edad < 0:
        raise ValueError("La edad no puede ser negativa.")

    print(f"Edad registrada correctamente: {edad}")

except ValueError as error:
    print(f"Error: {error}")
