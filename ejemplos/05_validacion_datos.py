# Ejemplo de validación de datos con manejo de excepciones

def solicitar_edad():
    while True:
        try:
            edad = int(input("Ingrese su edad: "))

            if edad <= 0:
                print("La edad debe ser mayor que cero.")
                continue

            return edad

        except ValueError:
            print("Error: debe ingresar un número entero.")


edad_usuario = solicitar_edad()
print(f"Edad válida registrada: {edad_usuario}")
